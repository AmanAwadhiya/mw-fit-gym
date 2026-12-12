from django.shortcuts import render, get_object_or_404
from .models import FitnessBenefit, FitnessCategory
from apps.facilities.models import Facility
from apps.branches.models import Branch


# def benefit_list(request):
#     benefits = FitnessBenefit.objects.filter(
#         is_active=True, category__is_active=True
#     ).select_related("category")

#     categories = FitnessCategory.objects.filter(is_active=True)

#     category_slug = request.GET.get("category")

#     if category_slug:
#         benefits = benefits.filter(category__slug=category_slug)

#     featured_benefits = benefits.filter(is_featured=True)

#     context = {
#         "benefits": benefits,
#         "categories": categories,
#         "featured_benefits": featured_benefits,
#     }

#     return render(request, "public/benefit_list.html", context)


def benefit_list(request):
    # FITNESS BENEFITS
    benefits = FitnessBenefit.objects.filter(
        is_active=True,
        category__is_active=True
    ).select_related("category")

    categories = FitnessCategory.objects.filter(is_active=True)

    category_slug = request.GET.get("category")

    if category_slug:
        benefits = benefits.filter(category__slug=category_slug)

    featured_benefits = benefits.filter(is_featured=True)

    # GYM FACILITIES
    facilities = Facility.objects.filter(
        is_active=True
    ).prefetch_related("branches")

    branches = Branch.objects.filter(is_active=True)

    branch_slug = request.GET.get("branch")

    if branch_slug:
        facilities = facilities.filter(branches__slug=branch_slug)

    context = {
        # Fitness Benefits
        "benefits": benefits,
        "categories": categories,
        "featured_benefits": featured_benefits,

        # Facilities
        "facilities": facilities.distinct(),
        "branches": branches,
        "selected_branch": branch_slug,
    }

    return render(request, "public/benefit_list.html", context)


def benefit_detail(request, slug):
    benefit = get_object_or_404(
        FitnessBenefit, slug=slug, is_active=True, category__is_active=True
    )

    related_benefits = FitnessBenefit.objects.filter(
        category=benefit.category, is_active=True
    ).exclude(id=benefit.id)[:3]

    context = {
        "benefit": benefit,
        "related_benefits": related_benefits,
    }

    return render(request, "public/benefit_detail.html", context)


