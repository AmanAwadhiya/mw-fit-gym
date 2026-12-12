
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import EnquiryForm
from apps.branches.models import Branch


def contact(request):
    branches = Branch.objects.filter(is_active=True)

    if request.method == "POST":
        form = EnquiryForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your enquiry has been submitted successfully!"
            )
            return redirect("contact:contact")

    else:
        form = EnquiryForm()

    return render(
        request,
        "public/contact.html",
        {
            "form": form,
            "branches": branches,
        },
    )
