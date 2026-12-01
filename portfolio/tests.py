from django.contrib.staticfiles import finders
from django.test import Client, TestCase


class PortfolioRoutesTests(TestCase):
    """Smoke tests verifying all portfolio pages and key static assets resolve."""

    def setUp(self):
        self.client = Client(HTTP_HOST="localhost")

    def test_pages_return_200(self):
        routes = [
            "/",
            "/unity/",
            "/django/",
            "/timeline/",
            "/react/",
            "/writing/",
            "/ai/",
            "/city/",
            "/hardware/",
        ]
        for route in routes:
            with self.subTest(route=route):
                response = self.client.get(route)
                self.assertEqual(response.status_code, 200)

    def test_unity_page_contains_rift_and_tiny_world(self):
        response = self.client.get("/unity/")
        html = response.content.decode()
        self.assertIn('data-project="rift"', html)
        self.assertIn('data-project="tiny-world"', html)
        self.assertIn('data-project="kingdom-ruins"', html)
        self.assertIn("/static/portfolio/img/rift-icon.webp", html)
        self.assertIn("/static/portfolio/img/rift.webp", html)
        self.assertIn("/static/portfolio/unity/Rift/index.html", html)

    def test_static_assets_exist(self):
        assets = [
            "portfolio/img/avatar.webp",
            "portfolio/img/rift-icon.webp",
            "portfolio/img/rift.webp",
            "portfolio/img/tiny-world-icon.webp",
            "portfolio/img/tinyworld.webp",
            "portfolio/img/kingdom-ruins-icon.webp",
            "portfolio/img/kingdom_ruins.webp",
            "portfolio/img/third-space-icon.webp",
            "portfolio/img/third-space.webp",
            "portfolio/img/finance-app-icon.webp",
            "portfolio/img/finance-app.webp",
            "portfolio/img/desk-assistant.webp",
            "portfolio/img/portfolio-website.webp",
            "portfolio/img/city_fallback.webp",
            "portfolio/img/tech_net_fallback.webp",
            "portfolio/img/tech_wave_fallback.webp",
            "portfolio/unity/Rift/index.html",
            "portfolio/unity/TinyWorld/index.html",
        ]
        for asset in assets:
            with self.subTest(asset=asset):
                self.assertIsNotNone(finders.find(asset))
