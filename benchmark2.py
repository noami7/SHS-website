import asyncio
from playwright.async_api import async_playwright
import time
import os

async def measure_requests(html_file):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        # Set a small viewport to make sure the sidebar is below the fold
        # Wait, the sidebar is float: left, so it might be visible on the left even in small screens?
        # In fact, the container is max-width 800px. With a viewport of 300x400, it'll still float left and might be visible depending on the height.
        # Let's just use a very small height viewport to force scrolling.
        context = await browser.new_context(viewport={"width": 300, "height": 200})
        page = await context.new_page()

        requests = []
        page.on("request", lambda request: requests.append(request.url))

        start_time = time.time()
        file_url = f"file://{os.path.abspath(html_file)}"
        await page.goto(file_url, wait_until="networkidle")
        end_time = time.time()

        await browser.close()
        return len(requests), requests, end_time - start_time

async def main():
    num_reqs, reqs, load_time = await measure_requests("index.html")
    print(f"Total requests: {num_reqs}")
    print(f"Load time: {load_time:.4f}s")
    for r in reqs:
        if "example.com" in r:
            print(f"Requested: {r}")

if __name__ == "__main__":
    asyncio.run(main())
