from rest_framework import serializers

from .models import AbcResource, Inventory, ResourceType


class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = ("inventory_id", "inventory_name", "max_item_capacity")


class ResourceTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResourceType
        fields = ("resource_type_id", "type_name")


class ResourceSerializer(serializers.ModelSerializer):
    inventory_id = serializers.IntegerField(read_only=True)
    resource_type_id = serializers.IntegerField(read_only=True)

    class Meta:
        model = AbcResource
        fields = (
            "abc_resource_id", "inventory_id", "resource_type_id",
            "resource_name", "max_number_of_resources", "current_number_of_resources",
        )
