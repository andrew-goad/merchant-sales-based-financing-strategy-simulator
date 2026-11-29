"""Check a served decision workbench with Playwright and Chromium.

Run python tools/check_study_switch.py http://localhost:8000/index.html.
The optional --browser selects an existing Chromium executable.
"""
import argparse

from playwright.sync_api import expect, sync_playwright


def check(page, url, width):
    page.set_viewport_size({"width": width, "height": 844})
    initial = url + "#study=local750&merchant=000462&view=case"
    page.goto(initial)
    case = page.locator("#case")
    expect(case).to_contain_text("$13,200.00")

    held = []
    pattern = "**/data/take4-journeys.js"
    page.route(pattern, lambda route: held.append(route))
    page.locator("#finderStudy").select_option("take4")
    page.locator("#finderMerchant").fill("462")
    with page.expect_request(pattern):
        page.locator("#finderSubmit").click()
    expect(case).to_have_attribute("aria-busy", "true")
    expect(case).to_contain_text("000462 in 750 · Local GUI")
    expect(case).not_to_contain_text("$13,200.00")
    expect(page.locator("#movement")).to_be_hidden()
    expect(page.locator("#applications")).to_be_hidden()

    held.pop().abort()
    retry = case.get_by_role("button", name="Retry this study")
    expect(retry).to_be_visible()
    expect(case).not_to_contain_text("$13,200.00")
    page.unroute(pattern)
    retry.click()
    expect(case).to_contain_text("$146,600.00")
    expect(page.locator("#movement")).to_be_visible()
    page.go_back()
    expect(case).to_contain_text("$13,200.00")

    if width == 390:
        before, after, distance = page.locator("#matrix").evaluate("""table => {
            const wrapper = table.parentElement;
            const label = table.tBodies[0].rows[0].cells[0];
            const left = label.getBoundingClientRect().left;
            wrapper.scrollLeft = wrapper.scrollWidth;
            return [left, label.getBoundingClientRect().left, wrapper.scrollLeft];
        }""")
        assert distance > 100 and abs(before - after) <= 1, (before, after, distance)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="HTTP URL of the served workbench")
    parser.add_argument("--browser")
    args = parser.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.browser)
        for viewport in (390, 1366):
            page = browser.new_page(reduced_motion="reduce")
            check(page, args.url, viewport)
            page.close()
        browser.close()
    print("PASS delayed, failed and retried study switches, Back and pinned matrix labels.")
