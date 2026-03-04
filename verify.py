import asyncio
from playwright.async_api import async_playwright
import os

async def verify():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        file_url = f"file://{os.path.abspath('index.html')}"
        await page.goto(file_url, wait_until="networkidle")

        img = page.locator('img[src="https://example.com/table.png"]')
        is_visible = await img.is_visible()

        loading_attr = await img.get_attribute("loading")

        print(f"Is table image visible? {is_visible}")
        print(f"Loading attribute: {loading_attr}")

        await browser.close()

        assert is_visible == True, "Image should still be visible"
        assert loading_attr == "lazy", "Loading attribute should be lazy"
        print("DOM structure and attributes verified.")

if __name__ == "__main__":
    asyncio.run(verify())
