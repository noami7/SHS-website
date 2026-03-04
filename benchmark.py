import asyncio
from playwright.async_api import async_playwright
import time
import os

async def measure_requests(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 800, "height": 300})

        requests = []
        page.on("request", lambda request: requests.append(request))

        start_time = time.time()
        await page.goto(url, wait_until="networkidle")
        load_time = time.time() - start_time

        image_requests = [req for req in requests if req.resource_type == "image"]
        print(f"Total image requests: {len(image_requests)}")
        print(f"Page load time: {load_time:.2f}s")

        await browser.close()
        return len(image_requests), load_time

async def main():
    url = f"file://{os.path.abspath('index.html')}"
    await measure_requests(url)

if __name__ == "__main__":
    asyncio.run(main())
