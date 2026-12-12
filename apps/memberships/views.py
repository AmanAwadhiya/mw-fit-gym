from django.shortcuts import render, get_object_or_404
from .models import MembershipPlan
from apps.offers.models import Offer


def membership_list(request):
    plans = MembershipPlan.objects.filter(is_active=True).prefetch_related("branches")

    offers = Offer.objects.filter(is_active=True)

    context = {
        "plans": plans,
        "offers": offers,
    }

    return render(request, "public/memberships.html", context)


def membership_detail(request, slug):
    plan = get_object_or_404(
        MembershipPlan.objects.prefetch_related("branches"), slug=slug, is_active=True
    )

    return render(request, "public/membership_detail.html", {"plan": plan})
