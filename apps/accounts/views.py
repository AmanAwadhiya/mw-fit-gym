from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.core.exceptions import ObjectDoesNotExist


@login_required
def dashboard(request):
    if request.user.is_superuser:
        return render(request, "admin/dashboard.html")

    try:
        profile = request.user.staff_profile
    except ObjectDoesNotExist:
        return render(request, "member/access_denied.html", status=403)

    if profile.role in ["manager", "staff"]:
        return redirect("staff:dashboard")

    return render(request, "member/access_denied.html", status=403)
