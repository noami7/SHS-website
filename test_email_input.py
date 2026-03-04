import unittest
import os
from playwright.sync_api import sync_playwright

class TestEmailInput(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()
        cls.page = cls.browser.new_page()

        # Block external requests
        cls.page.route("**/*", lambda route: route.abort() if route.request.url.startswith("http") else route.continue_())

        file_path = f"file://{os.path.abspath('index.html')}"
        cls.page.goto(file_path, wait_until="domcontentloaded")
        cls.email_input = cls.page.locator('#email')

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def test_email_input_exists(self):
        """Verify the email input exists."""
        self.assertEqual(self.email_input.count(), 1, "Email input not found")

    def test_email_input_type(self):
        """Verify the email input has type='email'."""
        type_attr = self.email_input.get_attribute('type')
        self.assertEqual(type_attr, 'email', f"Expected type 'email', got '{type_attr}'")

    def test_email_input_required(self):
        """Verify the email input is required."""
        is_required = self.email_input.evaluate('el => el.required')
        self.assertTrue(is_required, "Expected email input to be required")

if __name__ == "__main__":
    unittest.main()
