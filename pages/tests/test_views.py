from django.test import TestCase
from django.urls import reverse

from pages.models import Inquiry


class PageRenderTests(TestCase):
    def test_every_page_returns_200_with_one_h1(self):
        for name in ["pages:home", "pages:about", "pages:creators", "pages:contact"]:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.content.decode().count("<h1"), 1)

    def test_pages_use_their_own_title_and_description(self):
        home = self.client.get(reverse("pages:home")).content.decode()
        about = self.client.get(reverse("pages:about")).content.decode()

        self.assertIn(
            "<title>MTG Experience | Talent Management for Creators in Kenya</title>", home
        )
        self.assertIn(
            "<title>About MTG Experience | Creator Talent Management in Nairobi</title>", about
        )
        self.assertNotEqual(
            home.split('name="description" content="')[1].split('"')[0],
            about.split('name="description" content="')[1].split('"')[0],
        )

    def test_canonical_url_matches_the_requested_page(self):
        response = self.client.get(reverse("pages:creators"))
        self.assertContains(response, '<link rel="canonical" href="http://testserver/creators/" />')

    def test_unknown_url_returns_404(self):
        self.assertEqual(self.client.get("/no-such-page/").status_code, 404)


class ContactFormTests(TestCase):
    valid_payload = {
        "name": "Asha Kimani",
        "email": "asha@brand.co.ke",
        "company": "Brand Co",
        "phone": "+254700000000",
        "event_type": Inquiry.EventType.BRAND,
        "message": "We would like to book a creator for a product launch in Nairobi.",
    }

    def test_get_renders_an_empty_form(self):
        response = self.client.get(reverse("pages:contact"))
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, 'id="id_message"')
        self.assertFalse(Inquiry.objects.exists())

    def test_valid_submission_saves_and_redirects_to_thank_you(self):
        response = self.client.post(reverse("pages:contact"), self.valid_payload)

        self.assertRedirects(response, reverse("pages:thank_you"))
        inquiry = Inquiry.objects.get()
        self.assertEqual(inquiry.name, "Asha Kimani")
        self.assertEqual(inquiry.event_type, Inquiry.EventType.BRAND)
        self.assertFalse(inquiry.handled)

    def test_invalid_submission_redisplays_errors_and_saves_nothing(self):
        payload = self.valid_payload | {"email": "not-an-email", "message": "too short"}

        response = self.client.post(reverse("pages:contact"), payload)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Inquiry.objects.exists())
        self.assertContains(response, "Enter a valid email address")
        self.assertContains(response, "a little more detail")

    def test_submission_keeps_what_the_visitor_already_typed(self):
        payload = self.valid_payload | {"message": "short"}

        response = self.client.post(reverse("pages:contact"), payload)

        self.assertContains(response, 'value="Asha Kimani"')

    def test_honeypot_submission_is_rejected(self):
        payload = self.valid_payload | {"website": "http://spam.example"}

        response = self.client.post(reverse("pages:contact"), payload)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Inquiry.objects.exists())

    def test_thank_you_page_links_back_to_the_form(self):
        response = self.client.get(reverse("pages:thank_you"))

        self.assertContains(response, "Inquiry received")
        self.assertContains(response, reverse("pages:contact"))
