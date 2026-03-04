import asyncio
from playwright.async_api import async_playwright
import time
import os

async def measure_requests(html_file):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        requests = []
        page.on("request", lambda request: requests.append(request.url))

        start_time = time.time()
        # Use a file URL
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
