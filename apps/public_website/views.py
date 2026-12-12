from django.shortcuts import render  # type: ignore

# from apps.facilities.models import Facility
# from apps.branches.models import Branch
# from apps.fitness_benefits.models import (
#     FitnessBenefit,
#     FitnessCategory,
# )


def home(request):
    """M&WFiT Public Website Homepage."""
    context = {
        "gym_name": "M&WFiT",
        "highlights": [
            {
                "title": "Modern Equipment",
                "description": "Train with modern gym equipment designed for effective workouts.",
                "icon": "dumbbell",
            },
            {
                "title": "Expert Trainers",
                "description": "Get guidance and support from experienced fitness professionals.",
                "icon": "users",
            },
            {
                "title": "Flexible Membership",
                "description": "Choose membership options that match your fitness goals.",
                "icon": "calendar-check",
            },
        ],
        "facilities": [
            "Strength Training",
            "Cardio Training",
            "Personal Training",
            "Weight Training",
        ],
    }
    return render(request, "public/home.html", context)


def about(request):
    """M&WFiT About Us Page."""
    context = {
        "gym_name": "M&WFiT",
        "mission": "To empower individuals to build strength, improve their health, and achieve their fitness goals through quality facilities, expert guidance, and a supportive environment.",
        "vision": "To become a trusted fitness destination that inspires healthier lifestyles and makes fitness accessible to everyone.",
        "values": [
            {
                "title": "Discipline",
                "description": "Building consistency and dedication through regular training.",
                "icon": "target",
            },
            {
                "title": "Commitment",
                "description": "Staying committed to every individual's fitness journey.",
                "icon": "handshake",
            },
            {
                "title": "Community",
                "description": "Creating a supportive environment where everyone grows together.",
                "icon": "users",
            },
            {
                "title": "Excellence",
                "description": "Maintaining quality in equipment, facilities, and training.",
                "icon": "award",
            },
        ],
    }
    return render(request, "public/about.html", context)


# def facilities_page(request):
#     """Combined Fitness Benefits, Why Choose Us and Facilities page."""

#     # FITNESS BENEFITS
#     benefits = FitnessBenefit.objects.filter(
#         is_active=True, category__is_active=True
#     ).select_related("category")

#     categories = FitnessCategory.objects.filter(is_active=True)

#     category_slug = request.GET.get("category")

#     if category_slug:
#         benefits = benefits.filter(category__slug=category_slug)

#     featured_benefits = benefits.filter(is_featured=True)

#     # GYM FACILITIES
#     facilities = Facility.objects.filter(is_active=True).prefetch_related("branches")

#     branches = Branch.objects.filter(is_active=True)

#     branch_slug = request.GET.get("branch")

#     if branch_slug:
#         facilities = facilities.filter(branches__slug=branch_slug)

#     context = {
#         # Fitness Benefits
#         "benefits": benefits,
#         "categories": categories,
#         "featured_benefits": featured_benefits,
#         # Gym Facilities
#         "facilities": facilities.distinct(),
#         "branches": branches,
#         "selected_branch": branch_slug,
#     }

#     return render(request, "public/facilities.html", context)
