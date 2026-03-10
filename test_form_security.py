import unittest
from html.parser import HTMLParser
import os

class FormActionParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.form_actions = []

    def handle_starttag(self, tag, attrs):
        if tag == 'form':
            for attr, value in attrs:
                if attr == 'action':
                    self.form_actions.append(value)

class TestFormSecurity(unittest.TestCase):
    def test_form_action_is_secure(self):
        filepath = 'index.html'
        self.assertTrue(os.path.exists(filepath))

        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        parser = FormActionParser()
        parser.feed(content)

        self.assertIn('https://example.com/api/contact', parser.form_actions)
        for action in parser.form_actions:
            self.assertFalse(action.startswith('mailto:'), f"Insecure mailto: action found: {action}")

if __name__ == '__main__':
    unittest.main()
