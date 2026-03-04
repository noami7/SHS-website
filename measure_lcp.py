from playwright.sync_api import sync_playwright
import time
import statistics

def measure_lcp():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        lcps = []
        for _ in range(5):
            page = browser.new_page()

            # Use CDP to get LCP
            client = page.context.new_cdp_session(page)
            client.send("PerformanceTimeline.enable", {"eventTypes": ["largest-contentful-paint"]})

            lcp_value = [0]

            def handle_event(event):
                if event.get("metrics"):
                    for metric in event["metrics"]:
                        if metric["name"] == "largest-contentful-paint":
                            lcp_value[0] = metric["value"]

            page.goto("file://" + __import__("os").path.abspath("index.html"))

            # Wait a bit for LCP
            time.sleep(1)

            # We can also use PerformanceObserver in page.evaluate
            lcp = page.evaluate("""
                new Promise(resolve => {
                    new PerformanceObserver((entryList) => {
                        const entries = entryList.getEntries();
                        const lastEntry = entries[entries.length - 1];
                        resolve(lastEntry.startTime);
                    }).observe({type: 'largest-contentful-paint', buffered: true});

                    // Fallback resolve
                    setTimeout(() => resolve(-1), 1000);
                });
            """)

            if lcp != -1:
                lcps.append(lcp)

            page.close()

        browser.close()

        if lcps:
            return statistics.median(lcps)
        return -1

if __name__ == "__main__":
    median_lcp = measure_lcp()
    print(f"Median LCP: {median_lcp:.2f} ms")
