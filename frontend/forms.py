from django import forms

from api.models import Inventory, ResourceType


class StockForm(forms.Form):
    inventory = forms.ModelChoiceField(queryset=Inventory.objects.none())
    resource_type = forms.ModelChoiceField(queryset=ResourceType.objects.none(), label="Resource type")
    resource_name = forms.CharField(max_length=45, label="Resource name")
    max_number_of_resources = forms.IntegerField(min_value=1, max_value=1_000_000, label="Maximum units")
    current_number_of_resources = forms.IntegerField(min_value=0, max_value=1_000_000, label="Units in stock")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["inventory"].queryset = Inventory.objects.filter(is_deleted=0).order_by("inventory_name")
        self.fields["inventory"].label_from_instance = lambda obj: obj.inventory_name
        self.fields["resource_type"].queryset = ResourceType.objects.filter(is_deleted=0).order_by("type_name")
        self.fields["resource_type"].label_from_instance = lambda obj: obj.type_name

    def clean(self):
        data = super().clean()
        current = data.get("current_number_of_resources")
        maximum = data.get("max_number_of_resources")
        if current is not None and maximum is not None and current > maximum:
            self.add_error("current_number_of_resources", "Units in stock cannot exceed the maximum.")
        return data
