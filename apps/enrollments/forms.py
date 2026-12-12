from django import forms
from django.utils import timezone

from .models import Enrollment
from apps.memberships.models import MembershipPlan
from apps.branches.models import Branch
from apps.offers.models import Offer


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = [
            "membership",
            "branch",
            "offer",
            "full_name",
            "email",
            "phone",
            "gender",
            "date_of_birth",
            "start_date",
        ]

        widgets = {
            "membership": forms.Select(attrs={"class": "form-control"}),
            "branch": forms.Select(attrs={"class": "form-control"}),
            "offer": forms.Select(attrs={"class": "form-control"}),
            "full_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter your full name"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "Enter your email"}
            ),
            "phone": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter phone number"}
            ),
            "gender": forms.Select(attrs={"class": "form-control"}),
            "date_of_birth": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "start_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
        }

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     self.fields["offer"].required = False
    #     self.fields["gender"].required = False
    #     self.fields["date_of_birth"].required = False
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        today = timezone.localdate()

        # Only active membership plans
        self.fields["membership"].queryset = MembershipPlan.objects.filter(
            is_active=True
        )

        # Only active gym branches
        self.fields["branch"].queryset = Branch.objects.filter(is_active=True)

        # Only active and currently valid offers
        self.fields["offer"].queryset = Offer.objects.filter(
            is_active=True, 
            # valid_from__lte=today, valid_until__gte=today
        )

        # Optional fields
        self.fields["offer"].required = False
        self.fields["gender"].required = False
        self.fields["date_of_birth"].required = False

    def clean_date_of_birth(self):
        dob = self.cleaned_data.get("date_of_birth")

        if dob and dob > timezone.localdate():
            raise forms.ValidationError(
                "Date of birth cannot be in the future."
            )

        if dob and dob.year < 1900:
            raise forms.ValidationError(
                "Please enter a valid date of birth."
            )

        return dob
