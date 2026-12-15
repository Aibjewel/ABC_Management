from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse

from api.models import AbcResource, Inventory, ResourceType


class InventoryDemoTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo", verbosity=0)

    def test_dashboard_shows_seeded_stock(self):
        response = self.client.get(reverse("inventory-home"))
        self.assertContains(response, "Packing boxes")
        self.assertContains(response, "72 / 100")

    def test_search_filters_by_resource_name(self):
        response = self.client.get(reverse("inventory-home"), {"q": "label"})
        self.assertContains(response, "Label rolls")
        self.assertNotContains(response, "<strong>Packing boxes</strong>")

    def form_data(self, current=6):
        return {
            "inventory": Inventory.objects.get().pk,
            "resource_type": ResourceType.objects.get(type_name="Supplies").pk,
            "resource_name": "Demo tape", "max_number_of_resources": 10,
            "current_number_of_resources": current,
        }

    def test_add_resource_shows_in_dashboard_and_api(self):
        client = Client(enforce_csrf_checks=True)
        url = reverse("inventory-home")
        client.get(url)
        form = {**self.form_data(), "csrfmiddlewaretoken": client.cookies["csrftoken"].value}
        response = client.post(url, form, follow=True)
        self.assertContains(response, "Demo tape")
        detail = reverse("resource-detail", args=[AbcResource.objects.get(resource_name="Demo tape").pk])
        record = client.get(detail).json()
        self.assertEqual(record["current_number_of_resources"], 6)
        self.assertNotIn("created_by", record)

    def test_rejects_stock_above_capacity(self):
        response = self.client.post(reverse("inventory-home"), self.form_data(current=11))
        self.assertContains(response, "Units in stock cannot exceed the maximum.")
        self.assertFalse(AbcResource.objects.filter(resource_name="Demo tape").exists())

    def test_api_list_hides_deleted_stock_and_missing_detail_is_not_found(self):
        boxes = AbcResource.objects.get(resource_name="Packing boxes")
        boxes.is_deleted = 1
        boxes.save(update_fields=["is_deleted"])
        rows = self.client.get(reverse("resource-list")).json()
        self.assertNotIn("Packing boxes", {row["resource_name"] for row in rows})
        self.assertEqual(self.client.get(reverse("resource-detail", args=[boxes.pk])).status_code, 404)

    def test_seed_is_idempotent(self):
        call_command("seed_demo", verbosity=0)
        self.assertEqual(AbcResource.objects.count(), 3)
