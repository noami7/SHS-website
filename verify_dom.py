import asyncio
from playwright.async_api import async_playwright
import os

async def main():
    url = f"file://{os.path.abspath('index.html')}"
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 800, "height": 300})
        await page.goto(url, wait_until="networkidle")

        # Check if the lazy attribute is correctly applied to the apple image
        img_locator = page.locator('img[src="https://example.com/apple.png"]')
        loading_attr = await img_locator.get_attribute("loading")

        print(f"loading attribute value: {loading_attr}")
        assert loading_attr == "lazy", f"Expected 'lazy', got {loading_attr}"
        print("Verification passed: loading='lazy' is present.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
