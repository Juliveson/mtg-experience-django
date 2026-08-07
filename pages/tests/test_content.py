import re

from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from pages import site_data
from pages.forms import InquiryForm


class SiteDataTests(SimpleTestCase):
    def test_creator_slugs_are_unique(self):
        slugs = [creator["slug"] for creator in site_data.CREATORS]
        self.assertEqual(len(slugs), len(set(slugs)))

    def test_creators_are_fully_populated(self):
        for creator in site_data.CREATORS:
            with self.subTest(creator=creator["name"]):
                for key in ["name", "category", "image", "blurb", "link"]:
                    self.assertTrue(creator[key].strip())

    def test_images_are_https_urls(self):
        for key, url in site_data.IMAGES.items():
            with self.subTest(image=key):
                self.assertTrue(url.startswith("https://"))

    def test_nav_links_resolve(self):
        for link in site_data.NAV_LINKS:
            with self.subTest(link=link["label"]):
                self.assertTrue(reverse(link["url_name"]).startswith("/"))

    def test_stats_are_positive_numbers(self):
        self.assertTrue(site_data.STATS)
        for stat in site_data.STATS:
            with self.subTest(stat=stat["label"]):
                self.assertGreater(stat["value"], 0)


class NavigationTests(TestCase):
    def test_current_page_link_is_marked_for_assistive_tech(self):
        html = self.client.get(reverse("pages:about")).content.decode()
        marked = re.findall(r'href="([^"]+)"[^>]*aria-current="page"', html)

        self.assertTrue(marked)
        self.assertEqual(set(marked), {"/about/"})

    def test_header_and_footer_appear_on_every_page(self):
        for name in ["pages:home", "pages:about", "pages:creators", "pages:contact"]:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertContains(response, "data-menu-toggle")
                self.assertContains(response, site_data.BRAND["email"])

    def test_pages_reference_external_css_and_js_only(self):
        html = self.client.get(reverse("pages:home")).content.decode()

        self.assertIn('href="/static/css/main.css"', html)
        self.assertIn('src="/static/js/main.js"', html)
        self.assertNotIn("<style", html)


class InquiryFormTests(SimpleTestCase):
    def test_required_fields(self):
        form = InquiryForm(data={})
        self.assertFalse(form.is_valid())
        self.assertEqual(set(form.errors), {"name", "email", "event_type", "message"})

    def test_optional_company_and_phone(self):
        form = InquiryForm(
            data={
                "name": "Test",
                "email": "test@example.com",
                "event_type": "event",
                "message": "We are hosting a corporate event and need a host for the evening.",
            }
        )
        self.assertTrue(form.is_valid(), form.errors)
