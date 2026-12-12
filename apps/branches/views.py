from django.shortcuts import render, get_object_or_404  # type: ignore
from .models import Branch

def branch_list(request):
    branches = Branch.objects.filter(is_active=True)
    return render(request, "public/branches.html", {
        "branches": branches,
    })


def branch_detail(request, slug):
    branch = get_object_or_404(
        Branch,
        slug=slug,
        is_active=True
    )
    return render(request, "public/branch_detail.html", {
        "branch": branch,
    })