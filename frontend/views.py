from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from api.models import AbcResource
from .forms import StockForm


@require_http_methods(["GET", "HEAD", "POST"])
def index(request):
    form = StockForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        AbcResource.objects.create(
            **form.cleaned_data, created_by="Demo", created_date=timezone.now(), is_deleted=0
        )
        return redirect("inventory-home")

    query = request.GET.get("q", "").strip()[:45]
    resources = AbcResource.objects.select_related("inventory", "resource_type").filter(is_deleted=0)
    if query:
        resources = resources.filter(resource_name__icontains=query)
    return render(request, "frontend/index.html", {
        "form": form, "query": query, "resources": resources.order_by("resource_name")[:100],
    })
