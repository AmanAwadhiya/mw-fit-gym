from django.shortcuts import render, get_object_or_404
from .models import Facility
from apps.branches.models import Branch


def facility_list(request):
    facilities = Facility.objects.filter(is_active=True).prefetch_related("branches")

    branch_slug = request.GET.get("branch")

    if branch_slug:
        facilities = facilities.filter(branches__slug=branch_slug)

    branches = Branch.objects.filter(is_active=True)

    return render(
        request,
        "public/facilities.html",
        {
            "facilities": facilities.distinct(),
            "branches": branches,
            "selected_branch": branch_slug,
        },
    )


def facility_detail(request, slug):
    facility = get_object_or_404(
        Facility.objects.prefetch_related("branches"), slug=slug, is_active=True
    )

    return render(
        request,
        "public/facility_detail.html",
        {
            "facility": facility,
        },
    )
