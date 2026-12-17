
from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):

    def test_homepage_returns_200(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)

    def test_homepage_displays_correct_message(self):
        response = self.client.get('/')

        self.assertContains(
            response,
            'Hello!jenkins automatic trigger is working.'
        )
