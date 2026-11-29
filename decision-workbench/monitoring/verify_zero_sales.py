"""Replay the five offline panels under the recorded counter and a literal zero-sales counter."""
import argparse
import base64
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import struct

LABELS = ("PAID_OFF", "CURRENT", "WATCH", "UNDERPERFORMING", "SEVERE_SHORTFALL", "DORMANT_NO_REMITTANCE")
ROW = struct.Struct("<IIIiBBBBI")
# Digest of the uncompressed study ledger, independent of its JavaScript wrapper.
PANELS = {
    "local750": (130, "7938a76616e6e91cdc1e77e43da76b0eee6a4b04a8ea191b888e309ffc8304d0"),
    "take4": (150, "bb03500b26b5f5c5c663eb0d3ca21cde592030cd232e692994d666140e98d313"),
    "aws750": (136, "b7926c92cf227621c71b74e23ce1884406d997c7abdcea6abb295402322c6a11"),
    "aws2500": (429, "6d90da052e472ecb831d664c53119954e10ecf394eb7eb539676ef5efb514340"),
    "aws25000": (4342, "fd8aeadb287ec2c3d5836e508c706602faea927a145cae8f51cf51cf10ff9063"),
}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def rank(balance, day, no_payment, zero_sales_count, horizon, liquidity, max_three_paces):
    if balance == 0:
        return 0
    if day >= 14 and no_payment >= 14:
        return 5
    if (day >= 14 and (zero_sales_count >= 10 or horizon)) or (day >= 32 and max_three_paces < 500_000):
        return 4
    if (day >= 14 and no_payment >= 7) or (day >= 32 and max_three_paces < 750_000):
        return 3
    if (day >= 7 and liquidity) or (day >= 23 and max_three_paces < 900_000):
        return 2
    return 1

def run_study(directory, name):
    count, digest = PANELS[name]
    src = (directory / (name + "-daily.js")).read_text(encoding="utf-8").strip()
    prefix = 'window.MSBF_DAILY["' + name + '"]='
    require(src.startswith(prefix) and src.endswith(";"), "Unexpected data wrapper")
    data = json.loads(src[len(prefix):-1])
    index = data["index"]
    rows = gzip.decompress(base64.b64decode(data["base64"], validate=True))
    require(hashlib.sha256(rows).hexdigest() == digest, name + ": ledger hash mismatch")
    require(index["study"] == name and index["days"] == 120 and index["stride"] == ROW.size, "Invalid ledger metadata")
    by_key = index["accounts"]
    require(sorted(by_key.values()) == list(range(count)) and len(rows) == count * 120 * ROW.size, "Invalid ledger dimensions")
    bits = {flag: 1 << i for i, flag in enumerate(index["flagBits"])}
    totals = Counter()
    examples = []
    changed_keys = set()
    for merchant in sorted({k.rsplit(":", 1)[0] for k in by_key}):
        baseline = []
        for arm in ("B", "S"):
            key = merchant + ":" + arm
            if key not in by_key:
                continue
            positive_seen = False
            no_payment = 0
            zero_days = 0
            paces = []
            for day in range(1, 121):
                i = (by_key[key] * 120 + day - 1) * ROW.size
                sales, payment, balance, pace, family, state, flags, _, _ = ROW.unpack_from(rows, i)
                require(0xffffffff not in (sales, payment, balance) and pace != -2**31, f"{key} {day}: input missing")
                positive_seen = positive_seen or sales > 0
                zero_days = zero_days + 1 if sales == 0 else 0
                no_payment = no_payment + 1 if payment == 0 else 0
                recorded_count = zero_days + int(zero_days > 0 and positive_seen)
                require(bool(flags & bits["zero_sales_streak_alert_flag"]) == (recorded_count >= 10), f"{key} {day}: raw alert disagrees")
                paces.append(pace)
                horizon = bool(flags & bits["horizon_overrun_alert_flag"])
                liquid = bool(flags & bits["liquidity_stress_alert_flag"])
                old = rank(balance, day, no_payment, recorded_count, horizon, liquid, max(paces[-3:]))
                new = rank(balance, day, no_payment, zero_days, horizon, liquid, max(paces[-3:]))
                old_raw = old
                if arm == "B":
                    baseline.append((balance, old, new))
                elif baseline and baseline[day - 1][0] > 0 and balance > 0:
                    old = max(old, baseline[day - 1][1])
                    new = max(new, baseline[day - 1][2])
                require(LABELS[old] == index["states"][state], f"{key} {day}: archived status disagrees")
                require((old != old_raw) == bool(flags & bits["stress_status_floor_applied_flag"]), f"{key} {day}: stress floor disagrees")
                if balance > 0 and day >= 14:
                    totals["open_eligible_days"] += 1
                if zero_days == 9 and recorded_count == 10:
                    totals["early_raw_alert_days"] += 1
                    if balance > 0 and day >= 14:
                        totals["early_operational_family_days"] += 1
                if old != new:
                    totals["changed_status_days"] += 1
                    totals["changed_endpoint_statuses"] += int(day == 120)
                    changed_keys.add(key)
                    examples.append({"merchant_scenario": key, "day": day, "actual_consecutive_zero_days": zero_days,
                                     "closing_receivable_cents": balance, "recorded_primary_family": index["alerts"][family],
                                     "archived_status": LABELS[old], "literal_counter_status": LABELS[new]})
    return {"account_scenario_paths": count, "dated_account_days": 120*count, "open_eligible_days": totals["open_eligible_days"],
            "early_raw_alert_days": totals["early_raw_alert_days"], "early_operational_family_days": totals["early_operational_family_days"],
            "changed_status_days": totals["changed_status_days"], "changed_distinct_paths": len(changed_keys),
            "changed_endpoint_statuses": totals["changed_endpoint_statuses"], "source_status_or_floor_mismatches": 0,
            "ledger_sha256": digest, "changed_days": examples}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path, help="Directory containing the five *-daily.js study files")
    parser.add_argument("--output", type=Path, help="Optional destination for the JSON receipt")
    args = parser.parse_args()
    studies = {name:run_study(args.data_dir, name) for name in PANELS}
    counters = [key for key in next(iter(studies.values())) if key not in ("changed_days", "ledger_sha256")]
    totals = {key:sum(v[key] for v in studies.values()) for key in counters}
    actual = [totals[key] for key in ("dated_account_days", "early_raw_alert_days", "early_operational_family_days", "changed_status_days", "changed_endpoint_statuses")]
    require(actual == [622440,25,11,10,0], "The frozen five-study findings did not reproduce")
    receipt = json.dumps({"finding":"Zero-sales streak after a positive sale", "studies":studies, "totals":totals}, indent=2) + "\n"
    if args.output:
        args.output.write_text(receipt, encoding="utf-8")
    else:
        print(receipt, end="")
if __name__ == "__main__":
    main()
