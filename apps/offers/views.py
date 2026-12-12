from django.shortcuts import render
from django.utils import timezone
from .models import Offer


def offers_list(request):
    now = timezone.now()

    offers = Offer.objects.filter(
        is_active=True,
        valid_from__lte=now,
        valid_until__gte=now,
    ).order_by("-is_featured", "-created_at")

    offers = [offer for offer in offers if offer.is_available]

    return render(
        request,
        "public/offers.html",
        {
            "offers": offers,
            "featured_offers": [offer for offer in offers if offer.is_featured],
        },
    )
