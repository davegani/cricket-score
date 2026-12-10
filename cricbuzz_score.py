 
from playwright.sync_api import sync_playwright, TimeoutError

url = "https://www.cricbuzz.com/live-cricket-scores/169743/rsaw-vs-indw-one-off-test-india-women-tour-of-south-africa-2026"

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    print("Starting Cricket Score Automation...")

    try:
        page.goto(url, wait_until="domcontentloaded")

        print("Cricbuzz website opened successfully!")

        print("Searching for live cricket score...")

        score_element = page.locator(
            "div.flex.flex-row.font-bold.text-xl"
        ).filter(has_text="RSAW").first

        score_element.wait_for(
            state="visible",
            timeout=30000
        )

        score = score_element.inner_text()

        print("\n========== LIVE CRICKET SCORE ==========")
        print(score)
        print("========================================")

        page.screenshot(
            path="score.png",
            full_page=True
        )

        print("\nScreenshot saved successfully as score.png")

    except TimeoutError:
        print("Live score not found. Please check the match page.")

    finally:
        input("\nPress Enter to close the browser...")
        browser.close()
    browser = p.chromium.launch(headless=True)
