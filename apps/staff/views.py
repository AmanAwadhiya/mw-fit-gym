from django.contrib.auth.decorators import login_required
from django.core.exceptions import ObjectDoesNotExist
from django.shortcuts import render
from django.http import HttpResponseForbidden


@login_required
def dashboard(request):
    if request.user.is_superuser:
        return HttpResponseForbidden(
            "Gym Owner accounts should use the Owner dashboard."
        )

    try:
        profile = request.user.staff_profile
    except ObjectDoesNotExist:
        return HttpResponseForbidden("Staff profile not found.")

    if not profile.is_active or not request.user.is_active:
        return HttpResponseForbidden("Your account is inactive.")

    return render(
        request, "member/dashboard.html", {"profile": profile, "branch": profile.branch}
    )
