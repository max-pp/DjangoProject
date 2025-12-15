from django.test import TestCase
from django.urls import reverse

from crm.models import Client, Deal, Note


class CRMTests(TestCase):
    def setUp(self):
        self.client1 = Client.objects.create(name="Alice", phone="111", email="alice@test.com")
        self.client2 = Client.objects.create(name="Bob", phone="222", email="bob@test.com")

        self.deal_new = Deal.objects.create(
            client=self.client1,
            title="Deal NEW",
            amount=100,
            status=Deal.Status.NEW,
        )
        self.deal_won = Deal.objects.create(
            client=self.client2,
            title="Deal WON",
            amount=200,
            status=Deal.Status.WON,
        )

    def test_client_list_search_by_phone(self):
        url = reverse("crm:client_list")
        resp = self.client.get(url, {"q": "111"})
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Alice")
        self.assertNotContains(resp, "Bob")

    def test_api_deals_filter_by_status_new(self):
        url = reverse("crm:api_deals")
        resp = self.client.get(url, {"status": "new"})
        self.assertEqual(resp.status_code, 200)

        data = resp.json()
        titles = [d["title"] for d in data]

        self.assertIn("Deal NEW", titles)
        self.assertNotIn("Deal WON", titles)

    def test_add_note_on_deal_detail(self):
        url = reverse("crm:note_create_on_deal", kwargs={"pk": self.deal_new.pk})
        resp = self.client.post(url, {"text": "Test note"}, follow=True)

        self.assertEqual(resp.status_code, 200)
        self.assertTrue(Note.objects.filter(deal=self.deal_new, text="Test note").exists())
