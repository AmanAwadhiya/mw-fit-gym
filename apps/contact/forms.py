from django import forms
from .models import Enquiry


class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = [
            "name",
            "email",
            "phone",
            "enquiry_type",
            "subject",
            "message",
        ]

        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Your email address"}),
            "phone": forms.TextInput(attrs={"placeholder": "Your phone number"}),
            "enquiry_type": forms.Select(),
            "subject": forms.TextInput(attrs={"placeholder": "Enter subject"}),
            "message": forms.Textarea(
                attrs={"placeholder": "How can we help you?", "rows": 5}
            ),
        }
