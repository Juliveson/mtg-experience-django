import json
import re

from django.test import TestCase
from django.urls import reverse

JSON_LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.DOTALL)


def structured_data(html: str) -> list[dict]:
    return [json.loads(block) for block in JSON_LD.findall(html)]


class StructuredDataTests(TestCase):
    def test_every_page_emits_valid_organization_and_website_json_ld(self):
        for name in ["pages:home", "pages:about", "pages:creators", "pages:contact"]:
            with self.subTest(page=name):
                blocks = structured_data(self.client.get(reverse(name)).content.decode())
                types = [block["@type"] for block in blocks]

                self.assertIn("Organization", types)
                self.assertIn("WebSite", types)

    def test_creators_page_lists_every_creator_as_a_person(self):
        from pages.site_data import CREATORS

        blocks = structured_data(self.client.get(reverse("pages:creators")).content.decode())
        collection = next(b for b in blocks if b["@type"] == "CollectionPage")
        people = collection["mainEntity"]["itemListElement"]

        self.assertEqual(len(people), len(CREATORS))
        self.assertEqual([p["item"]["name"] for p in people], [c["name"] for c in CREATORS])
        self.assertEqual([p["position"] for p in people], list(range(1, len(CREATORS) + 1)))

    def test_sub_pages_carry_a_breadcrumb_trail(self):
        for name, label in [("pages:about", "About"), ("pages:contact", "Contact")]:
            with self.subTest(page=name):
                blocks = structured_data(self.client.get(reverse(name)).content.decode())
                crumbs = next(b for b in blocks if "breadcrumb" in b)["breadcrumb"]

                self.assertEqual(crumbs["@type"], "BreadcrumbList")
                self.assertEqual([c["name"] for c in crumbs["itemListElement"]], ["Home", label])


class MetaTagTests(TestCase):
    def test_social_cards_are_present(self):
        html = self.client.get(reverse("pages:home")).content.decode()

        for tag in [
            'property="og:title"',
            'property="og:description"',
            'property="og:image"',
            'property="og:url"',
            'name="twitter:card" content="summary_large_image"',
        ]:
            with self.subTest(tag=tag):
                self.assertIn(tag, html)

    def test_pages_are_indexable_with_large_image_previews(self):
        self.assertContains(
            self.client.get(reverse("pages:home")),
            'content="index, follow, max-image-preview:large, max-snippet:-1"',
        )

    def test_images_declare_alt_text_and_intrinsic_size(self):
        html = self.client.get(reverse("pages:creators")).content.decode()
        images = re.findall(r"<img\b[^>]*>", html)

        self.assertTrue(images)
        for image in images:
            with self.subTest(image=image):
                self.assertIn("alt=", image)
                self.assertIn("width=", image)
                self.assertIn("height=", image)


class RobotsAndSitemapTests(TestCase):
    def test_robots_txt_allows_crawling_and_points_at_the_sitemap(self):
        response = self.client.get("/robots.txt")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/plain; charset=utf-8")
        body = response.content.decode()
        self.assertIn("User-agent: *", body)
        self.assertIn("Disallow: /admin/", body)
        self.assertIn("Sitemap: http://testserver/sitemap.xml", body)

    def test_sitemap_lists_every_public_page_with_priorities(self):
        response = self.client.get("/sitemap.xml")
        body = response.content.decode()

        self.assertEqual(response.status_code, 200)
        for path in ["/", "/about/", "/creators/", "/contact/"]:
            with self.subTest(path=path):
                self.assertIn(f"<loc>https://testserver{path}</loc>", body)
        self.assertIn("<priority>1.0</priority>", body)

    def test_sitemap_excludes_admin_and_thank_you(self):
        body = self.client.get("/sitemap.xml").content.decode()

        self.assertNotIn("/admin/", body)
        self.assertNotIn("thank-you", body)
