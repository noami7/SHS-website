import asyncio
from playwright.async_api import async_playwright
import os

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Route external requests to avoid timeouts (especially fonts/images)
        await page.route("**/*", lambda route: route.abort() if route.request.resource_type in ["image", "font"] else route.continue_())

        file_path = f"file://{os.path.abspath('index.html')}"
        print(f"Loading page: {file_path}")
        await page.goto(file_path, wait_until="domcontentloaded")

        # Locate the form and check its action
        form_locator = page.locator(".contact-form form")

        action = await form_locator.get_attribute("action")
        method = await form_locator.get_attribute("method")
        enctype = await form_locator.get_attribute("enctype")

        print(f"Form action: {action}")
        print(f"Form method: {method}")
        print(f"Form enctype: {enctype}")

        assert action == "https://formspree.io/f/your_form_id", f"Expected action 'https://formspree.io/f/your_form_id', got '{action}'"
        assert method == "post", f"Expected method 'post', got '{method}'"
        assert enctype is None, f"Expected enctype to be None (removed), got '{enctype}'"

        print("Verification passed! Form action has been updated correctly.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
