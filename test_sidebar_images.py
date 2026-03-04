import unittest
import os
from playwright.sync_api import sync_playwright

class TestSidebarImages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()
        cls.page = cls.browser.new_page()

        # Block external resources to avoid timeouts
        cls.page.route("**/*", lambda route: route.abort() if route.request.url.startswith("http") else route.continue_())

        # Load the local index.html file
        file_path = f"file://{os.path.abspath('index.html')}"
        cls.page.goto(file_path, wait_until="domcontentloaded")

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def test_sidebar_images_exist(self):
        # Find all images in the sidebar
        sidebar_images = self.page.locator('.sidebar img')

        # Check that there are exactly 3 images
        self.assertEqual(sidebar_images.count(), 3, "Expected exactly 3 images in the sidebar")

        expected_images = [
            {"src": "https://example.com/book.png", "alt": "ספרים"},
            {"src": "https://example.com/table.png", "alt": "שולחן"},
            {"src": "https://example.com/apple.png", "alt": "תפוח"}
        ]

        # Verify each image's src and alt attributes
        for i in range(3):
            img = sidebar_images.nth(i)
            src = img.get_attribute("src")
            alt = img.get_attribute("alt")

            self.assertEqual(src, expected_images[i]["src"])
            self.assertEqual(alt, expected_images[i]["alt"])

if __name__ == "__main__":
    unittest.main()
