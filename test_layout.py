import os
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Block external requests to avoid timeouts (like fonts and googleusercontent images)
        def handle_route(route):
            url = route.request.url
            if url.startswith("http"):
                route.abort()
            else:
                route.continue_()

        page.route("**/*", handle_route)

        # Load the local index.html
        filepath = f"file://{os.path.abspath('index.html')}"
        page.goto(filepath, wait_until="domcontentloaded")

        # Verify that the core elements are present
        assert page.locator('h1:has-text("שיעורים פרטיים")').is_visible()
        assert page.locator('h2:has-text("קצת עליי")').is_visible()
        assert page.locator('h2:has-text("הדרך שלי")').is_visible()
        assert page.locator('h2:has-text("צרו קשר")').is_visible()

        # Verify that the deleted classes are absent
        assert page.locator('.sidebar').count() == 0
        assert page.locator('.content').count() == 0
        assert page.locator('.clear').count() == 0

        print("All layout and DOM state assertions passed successfully!")
        browser.close()

if __name__ == "__main__":
    run()
