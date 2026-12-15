from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from api.models import AbcResource, Inventory, ResourceType


class Command(BaseCommand):
    help = "Create a small, fictional inventory for the local demo."

    @transaction.atomic
    def handle(self, *args, **options):
        audit = {"created_by": "Demo", "created_date": timezone.now(), "is_deleted": 0}
        warehouse, _ = Inventory.objects.get_or_create(
            inventory_name="Demo Warehouse",
            defaults={**audit, "abc_client_id": 1, "storage_type_id": 1, "max_item_capacity": 500},
        )
        for category, name, current, maximum in [
            ("Supplies", "Packing boxes", 72, 100),
            ("Supplies", "Label rolls", 12, 40),
            ("Tools", "Safety cutters", 8, 15),
        ]:
            resource_type, _ = ResourceType.objects.get_or_create(type_name=category, defaults=audit)
            AbcResource.objects.get_or_create(
                resource_name=name, inventory=warehouse, resource_type=resource_type,
                defaults={**audit, "current_number_of_resources": current, "max_number_of_resources": maximum},
            )
        self.stdout.write(self.style.SUCCESS("Demo inventory ready."))
