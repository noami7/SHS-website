import unittest
import os
from playwright.sync_api import sync_playwright

class TestProfileImage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(headless=True)
        cls.page = cls.browser.new_page()

        file_path = f"file://{os.path.abspath('index.html')}"

        # Block external resources (fonts, stylesheets, external images)
        # to prevent timeouts and make tests fast and reliable
        def block_routes(route):
            if route.request.resource_type in ["image", "font", "stylesheet"]:
                route.abort()
            else:
                route.continue_()

        cls.page.route("**/*", block_routes)
        cls.page.goto(file_path, wait_until="domcontentloaded")

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def test_profile_image_presence(self):
        """Test that the profile image exists."""
        img_locator = self.page.locator("header .profile-img")
        self.assertEqual(img_locator.count(), 1, "Exactly one profile image should be in the header")

    def test_profile_image_src(self):
        """Test that the profile image has a valid src."""
        img_locator = self.page.locator("header .profile-img")
        src = img_locator.get_attribute("src")
        self.assertIsNotNone(src, "Profile image must have a src attribute")
        self.assertTrue(src.startswith("http"), "Profile image src should be a valid URL")

    def test_profile_image_alt(self):
        """Test that the profile image has an alt text for accessibility."""
        img_locator = self.page.locator("header .profile-img")
        alt = img_locator.get_attribute("alt")
        self.assertIsNotNone(alt, "Profile image must have an alt attribute for accessibility")
        self.assertEqual(alt.strip(), "תמונה של נועם", "Profile image alt text should match expected")

    def test_profile_image_dimensions(self):
        """Test that the profile image has explicit width and height to prevent CLS."""
        img_locator = self.page.locator("header .profile-img")
        width = img_locator.get_attribute("width")
        height = img_locator.get_attribute("height")

        self.assertEqual(width, "150", "Profile image should have width=150")
        self.assertEqual(height, "150", "Profile image should have height=150")

if __name__ == "__main__":
    unittest.main()
