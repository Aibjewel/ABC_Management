from django.db import models


class AbcResource(models.Model):
    abc_resource_id = models.AutoField(primary_key=True)
    inventory = models.ForeignKey("Inventory", on_delete=models.PROTECT, db_column="inventory_id")
    resource_type = models.ForeignKey("ResourceType", on_delete=models.PROTECT, db_column="resource_type_id")
    resource_name = models.CharField(max_length=45)
    max_number_of_resources = models.BigIntegerField()
    current_number_of_resources = models.BigIntegerField()
    created_by = models.CharField(max_length=45)
    created_date = models.DateTimeField()
    modified_by = models.CharField(max_length=45, blank=True, null=True)
    modified_date = models.DateTimeField(blank=True, null=True)
    is_deleted = models.IntegerField()

    class Meta:
        db_table = 'abc_resource'


class Inventory(models.Model):
    inventory_id = models.AutoField(primary_key=True)
    abc_client_id = models.IntegerField()
    inventory_name = models.CharField(max_length=45)
    storage_type_id = models.IntegerField()
    max_item_capacity = models.BigIntegerField()
    address_id = models.IntegerField(null=True)
    created_by = models.CharField(max_length=45)
    created_date = models.DateTimeField()
    modified_by = models.CharField(max_length=45, blank=True, null=True)
    modified_date = models.DateTimeField(blank=True, null=True)
    is_deleted = models.IntegerField()

    class Meta:
        db_table = 'inventory'

class ResourceType(models.Model):
    resource_type_id = models.AutoField(primary_key=True)
    type_name = models.CharField(max_length=45)
    created_by = models.CharField(max_length=45)
    created_date = models.DateTimeField()
    modified_by = models.CharField(max_length=45, blank=True, null=True)
    modified_date = models.DateTimeField(blank=True, null=True)
    is_deleted = models.IntegerField()

    class Meta:
        db_table = 'resource_type'
