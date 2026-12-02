import unittest
from unittest.mock import MagicMock, patch

from app import create_app


class FamilyTitleTests(unittest.TestCase):
    def test_titles_use_family_name_and_fallback(self):
        db = MagicMock()
        with patch("app.init_mongo"), patch("app.get_db", return_value=db):
            app = create_app({"TESTING": True, "SECRET_KEY": "test"})
            client = app.test_client()
            db.family_settings.find_one.return_value = {"family_name": "幸福之家"}
            response = client.get("/missing-page")
            self.assertIn("<title>404 &middot; 幸福之家</title>", response.get_data(as_text=True))
            # CSRF rejection occurs before family preferences are loaded.
            response = client.post("/logout")
            self.assertIn("<title>400 &middot; 幸福之家</title>", response.get_data(as_text=True))
            db.family_settings.find_one.return_value = {}
            response = client.get("/missing-page")
            self.assertIn("<title>404 &middot; Questly</title>", response.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
