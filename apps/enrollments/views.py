from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib import messages

from .forms import EnrollmentForm
from .models import Enrollment


# @login_required
def join_now(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)

        if form.is_valid():
            enrollment = form.save(commit=False)
            membership = enrollment.membership
            branch = enrollment.branch
            offer = enrollment.offer

            # Validate membership
            if not membership.is_active:
                form.add_error("membership", "This plan is currently unavailable.")
                return render(
                    request, "public/enrollments/join_now.html", {"form": form}
                )

            # Validate branch belongs to membership
            if not membership.branches.filter(pk=branch.pk).exists():
                form.add_error(
                    "branch", "This branch is not available for the selected plan."
                )
                return render(
                    request, "public/enrollments/join_now.html", {"form": form}
                )

            # Calculate membership price
            price = Decimal(str(membership.final_price))

            # Validate and calculate offer
            discount = Decimal("0.00")

            if offer:
                if not offer.is_available:
                    form.add_error("offer", "This offer is expired or unavailable.")
                    return render(
                        request, "public/enrollments/join_now.html", {"form": form}
                    )

                if not offer.membership_plans.filter(pk=membership.pk).exists():
                    form.add_error(
                        "offer", "This offer is not applicable to this membership."
                    )
                    return render(
                        request, "public/enrollments/join_now.html", {"form": form}
                    )

                if offer.discount_type == "percentage":
                    discount = (
                        price * Decimal(str(offer.discount_value)) / Decimal("100")
                    )
                else:
                    discount = Decimal(str(offer.discount_value))

                discount = min(discount, price)

            if enrollment.start_date < timezone.localdate():
                form.add_error("start_date", "Select today or a future date.")
                return render(
                    request, "public/enrollments/join_now.html", {"form": form}
                )

            enrollment.user = request.user
            enrollment.email = request.user.email or enrollment.email
            enrollment.membership_price = price
            enrollment.discount_amount = discount
            enrollment.final_amount = price - discount
            enrollment.status = "pending"
            enrollment.save()

            messages.success(request, "Your joining request has been submitted!")

            return redirect(
                "enrollments:enrollment_success", enrollment_id=enrollment.enrollment_id
            )

    else:
        form = EnrollmentForm()

    return render(request, "public/enrollments/join_now.html", {"form": form})


@login_required
def enrollment_success(request, enrollment_id):
    enrollment = get_object_or_404(
        Enrollment, enrollment_id=enrollment_id, user=request.user
    )

    return render(
        request,
        "public/enrollments/enrollment_success.html",
        {"enrollment": enrollment},
    )
