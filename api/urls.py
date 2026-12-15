from django.urls import path

from . import views

urlpatterns = [
    path("abcResource/", views.resources, name="resource-list"),
    path("abcResource/<int:pk>/", views.resources, name="resource-detail"),
    path("inventory/", views.inventories, name="inventory-list"),
    path("inventory/<int:pk>/", views.inventories, name="inventory-detail"),
    path("inventoryDDLX/", views.inventories, name="inventory-dropdown"),
    path("resourceType/", views.resource_types, name="resource-type-list"),
    path("resourceType/<int:pk>/", views.resource_types, name="resource-type-detail"),
]
