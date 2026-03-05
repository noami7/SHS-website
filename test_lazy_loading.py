import asyncio
from playwright.async_api import async_playwright
import pathlib

async def test_lazy_loading():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Block external resources to avoid timeouts
        await page.route("**/*", lambda route: route.abort() if route.request.resource_type in ["image", "stylesheet", "font"] else route.continue_())

        # Load the local index.html file
        file_url = pathlib.Path('index.html').absolute().as_uri()
        await page.goto(file_url, wait_until="domcontentloaded")

        # Verify the sidebar images have loading="lazy"
        images = await page.locator('.sidebar img').all()
        assert len(images) == 3, f"Expected 3 images in sidebar, found {len(images)}"

        for i, img in enumerate(images):
            loading_attr = await img.get_attribute('loading')
            assert loading_attr == 'lazy', f"Image {i+1} is missing loading='lazy' attribute. Found: {loading_attr}"

        print("✅ Lazy loading verification passed: All sidebar images have loading='lazy'.")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(test_lazy_loading())
