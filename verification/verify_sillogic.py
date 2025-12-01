
from playwright.sync_api import Page, expect, sync_playwright

def test_sillogic_home(page: Page):
    # 1. Go to home page
    print("Navigating to http://localhost:3010")
    page.goto("http://localhost:3010")

    # 2. Wait for content
    print("Waiting for SILLOGIC heading")
    # Increase timeout as dev server might compile on first request
    expect(page.get_by_role("heading", name="SILLOGIC")).to_be_visible(timeout=30000)

    # 3. Take screenshot
    print("Taking screenshot")
    page.screenshot(path="/home/jules/verification/sillogic_home.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            test_sillogic_home(page)
        except Exception as e:
            print(f"Error: {e}")
            page.screenshot(path="/home/jules/verification/error.png")
            raise e
        finally:
            browser.close()
