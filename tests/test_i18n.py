import re
import unittest
from unittest.mock import MagicMock, patch

from app import create_app


class LanguageTests(unittest.TestCase):
    def test_family_default_and_device_choice(self):
        db = MagicMock()
        db.family_settings.find_one.return_value = {"default_locale": "en"}
        with patch("app.init_mongo"), patch("app.get_db", return_value=db), \
                patch("app.views.auth.get_db", return_value=db), \
                patch("app.views.auth.has_any_parent", return_value=True):
            app = create_app({"TESTING": True, "SECRET_KEY": "test"})
            client = app.test_client()
            response = client.get("/login")
            html = response.get_data(as_text=True)
            self.assertIn('<html lang="en">', html)
            self.assertIn("Username or email", html)
            token = re.search(r'name="_csrf" value="([^"]+)"', html).group(1)
            response = client.post("/language", data={"_csrf": token, "locale": "zh_CN", "next": "/login"})
            self.assertEqual(response.status_code, 302)
            self.assertIn("用户名或邮箱", client.get("/login").get_data(as_text=True))
            self.assertEqual(client.post("/language", data={"_csrf": token, "locale": "bad"}).status_code, 400)
            client.post("/language", data={"_csrf": token, "locale": ""})
            self.assertIn("Username or email", client.get("/login").get_data(as_text=True))

    def test_all_templates_compile(self):
        with patch("app.init_mongo"):
            app = create_app({"TESTING": True, "SECRET_KEY": "test"})
            for template in app.jinja_env.list_templates():
                with self.subTest(template=template):
                    app.jinja_env.get_template(template)


if __name__ == "__main__":
    unittest.main()
