from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_safe

from .models import AbcResource, Inventory, ResourceType
from .serializers import InventorySerializer, ResourceSerializer, ResourceTypeSerializer


def read_only(model, serializer):
    @require_safe
    def endpoint(request, pk=None):
        records = model.objects.filter(is_deleted=0).order_by("pk")
        if pk is not None:
            return JsonResponse(serializer(get_object_or_404(records, pk=pk)).data)
        return JsonResponse(serializer(records, many=True).data, safe=False)
    return endpoint


resources = read_only(AbcResource, ResourceSerializer)
inventories = read_only(Inventory, InventorySerializer)
resource_types = read_only(ResourceType, ResourceTypeSerializer)
