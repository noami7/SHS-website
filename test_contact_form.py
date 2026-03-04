import unittest
from playwright.sync_api import sync_playwright
import os

class TestContactForm(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def setUp(self):
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

        # Block external resources to avoid timeouts
        self.page.route("**/*", lambda route: route.abort() if route.request.url.startswith("http") else route.continue_())

        file_path = f"file://{os.path.abspath('index.html')}"
        self.page.goto(file_path, wait_until="domcontentloaded")

    def tearDown(self):
        self.context.close()

    def test_contact_form_attributes(self):
        form = self.page.locator(".contact-form form")
        self.assertTrue(form.is_visible())

        self.assertEqual(form.get_attribute("action"), "mailto:youremail@example.com")
        self.assertEqual(form.get_attribute("method"), "post")
        self.assertEqual(form.get_attribute("enctype"), "text/plain")

    def test_contact_form_fields(self):
        name_input = self.page.locator("input#name")
        self.assertTrue(name_input.is_visible())
        self.assertEqual(name_input.get_attribute("type"), "text")
        self.assertEqual(name_input.get_attribute("name"), "name")
        self.assertIsNotNone(name_input.get_attribute("required"))

        email_input = self.page.locator("input#email")
        self.assertTrue(email_input.is_visible())
        self.assertEqual(email_input.get_attribute("type"), "email")
        self.assertEqual(email_input.get_attribute("name"), "email")
        self.assertIsNotNone(email_input.get_attribute("required"))

        message_textarea = self.page.locator("textarea#message")
        self.assertTrue(message_textarea.is_visible())
        self.assertEqual(message_textarea.get_attribute("name"), "message")
        self.assertIsNotNone(message_textarea.get_attribute("required"))

    def test_contact_form_submit_button(self):
        submit_button = self.page.locator(".contact-form button[type='submit']")
        self.assertTrue(submit_button.is_visible())
        self.assertEqual(submit_button.text_content().strip(), "שלח")

if __name__ == "__main__":
    unittest.main()
