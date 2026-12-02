"""Render the public field key from the unmodified RC21 A3 operator dictionary."""
import argparse
from collections import Counter
from hashlib import sha256
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'decision-workbench' / 'parameter-guide'
SOURCE = SITE / 'RC21-A3-field-dictionary.json'
CATEGORY = {
    'RUN_AND_POPULATION': 'Run and population', 'POPULATION_DESIGN': 'Merchant population',
    'SOURCE_AND_DATA_QUALITY': 'Source and data quality', 'POS_GENERATION': 'Daily sales',
    'DEPOSIT_AND_LIQUIDITY': 'Deposits and liquidity', 'APPLICATION_AND_PRODUCT': 'Application and terms',
    'CAPACITY_AND_BURDEN': 'Repayment capacity', 'VERIFICATION_AND_FRAUD': 'Verification and fraud',
    'CREDIT_RISK_PROXY': 'Credit risk proxy', 'EAD_LGD_EXPECTED_LOSS': 'Exposure and modeled loss',
    'SCENARIO_OVERLAYS': 'Economic scenarios', 'QA_AND_ACCEPTANCE': 'Quality and acceptance',
    'CONTROL_AND_BOUNDARIES': 'Use boundaries', 'STRATEGY': 'Financing policy', 'RUN_WORKFLOW': 'Console workflow'
}
ACCESS = {'population':'Population input', 'policy':'Policy input', 'workflow':'Run setup',
          'fixed':'Fixed', 'unverified':'Binding unverified'}
BASE = 'https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/'
REPO = 'https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator'
RELEASE = REPO + '/releases/tag/msbf-research-assets-2026-11'
PNG = 'MSBF-Merchant-Financing-Parameter-Map.png'
PDF = 'MSBF-Parameter-Map-and-Field-Key.pdf'

def access(e):
    if e['category'] == 'STRATEGY':
        return 'policy'
    if e['availability'].startswith('Editable for a new population;'):
        return 'population'
    if e['availability'] == 'Binding not established':
        return 'unverified'
    if e['availability'] == 'Fixed in this release':
        return 'fixed'
    if e['availability'].startswith('Editable'):
        return 'workflow'
    raise ValueError(e['availability'])

def value(row):
    selected = [v for k, v in row.items() if k == 'value' or k.startswith('value_')]
    if len(selected) != 1:
        raise ValueError(row)
    v = selected[0]
    if isinstance(v, bool):
        return str(v).lower()
    if isinstance(v, list):
        return ', '.join(map(str, v))
    return str(v)

def detail(e):
    h = lambda s: escape(str(s))
    parts = []
    for label, key in [('What it means','plain'),('How the engine uses it','mechanism'),('What changes','impact'),
                       ('Allowed values and checks','guidance'),('Matched replay','comparison')]:
        s = e.get(key) or (e.get('constraints') if key == 'guidance' else None)
        if s:
            parts.append(f'<dt>{label}</dt><dd>{h(s)}</dd>')
    if e.get('minimum') is not None and e.get('maximum') is not None:
        parts.append(f'<dt>Registered bounds</dt><dd>{h(e["minimum"])} to {h(e["maximum"])} · {h(e["unit"])}. The console checks combinations as well as individual values.</dd>')
    rows = ''.join(f'<tr><th scope="row">{h(d.get("scope_key", "Global"))}</th><td>{h(value(d))}</td></tr>' for d in e['defaults'])
    default = '' if not rows else f'<details class="secondary"><summary>Registered defaults and scopes ({len(e["defaults"])})</summary><table><thead><tr><th>Scope</th><th>Registered value</th></tr></thead><tbody>{rows}</tbody></table></details>'
    src = e.get('definition_source') or {}
    refs = list(e.get('references') or [])
    if src:
        refs.insert(0, src['path'] + (f' · line {src["line"]}' if src.get('line') else ''))
    notes = ''.join(f'<li><code>{h(s)}</code></li>' for s in refs)
    evidence = '<details class="secondary"><summary>Operator source</summary>' + (f'<ul>{notes}</ul>' if notes else '') + '<p>Find this field ID in the <a href="RC21-A3-field-dictionary.json">released dictionary</a> or inspect the console and engine in the <a href="'+RELEASE+'">Windows operator release</a>.</p></details>'
    i = e['id']
    a = access(e)
    return f'''<details id="field-{i}" class="field" data-category="{e['category']}" data-access="{a}">
<summary><span><strong>{h(e['title'])}</strong> <code>{h(i)}</code></span><span class="badge {a}">{ACCESS[a]}</span></summary>
<div class="field-body"><p class="availability">{h(e['availability'])}</p><dl>{''.join(parts)}</dl>{default}{evidence}<a class="permalink" href="#field-{i}">Link to this field</a></div></details>'''

def render():
    if sha256(SOURCE.read_bytes()).hexdigest() != '711a24573e2901dc401c3af0850999305af75ddfc1fe3a7dc68bd401f4bd5ad3':
        raise ValueError('Source differs from the released RC21 A3 dictionary.')
    es = json.loads(SOURCE.read_bytes())['entries']
    n = Counter(map(access, es))
    assert n == dict(population=57, policy=10, workflow=13, fixed=38, unverified=62)
    assert len({e['id'] for e in es}) == 180
    sections = []
    for cat in ['STRATEGY','POPULATION_DESIGN','POS_GENERATION','DEPOSIT_AND_LIQUIDITY','APPLICATION_AND_PRODUCT','SCENARIO_OVERLAYS','RUN_WORKFLOW','RUN_AND_POPULATION','SOURCE_AND_DATA_QUALITY','CAPACITY_AND_BURDEN','VERIFICATION_AND_FRAUD','CREDIT_RISK_PROXY','EAD_LGD_EXPECTED_LOSS','QA_AND_ACCEPTANCE','CONTROL_AND_BOUNDARIES']:
        fields = [e for e in es if e['category'] == cat]
        sections.append('<section class="group"><h3>'+CATEGORY[cat]+' <small>'+str(len(fields))+'</small></h3>'+''.join(map(detail, fields))+'</section>')
    opt = lambda kv: ''.join(f'<option value="{k}">{v}</option>' for k,v in kv)
    return (ROOT / 'tools' / 'parameter_guide_template.html').read_text().replace('@fields@','\n'.join(sections)).replace('@access@',opt((k, f'{v} ({n[k]})') for k,v in ACCESS.items())).replace('@category@',opt(CATEGORY.items())).replace('@release@',RELEASE).replace('@base@',BASE).replace('@png@',PNG).replace('@pdf@',PDF)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    page = SITE / 'index.html'
    rendered = render()
    if args.check:
        if page.read_text() != rendered:
            raise SystemExit('Rebuild the field key with tools/build_parameter_field_guide.py')
    else:
        page.write_text(rendered)

