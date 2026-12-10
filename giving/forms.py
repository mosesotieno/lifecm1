from django import forms
from .models import Donation


class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ["donor_name", "phone_number", "email", "amount", "purpose"]
        widgets = {
            "donor_name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "07XX XXX XXX"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
            "amount": forms.NumberInput(attrs={"min": "1", "step": "1", "placeholder": "1000"}),
        }