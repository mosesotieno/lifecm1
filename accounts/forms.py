from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Member


class MemberSignupForm(UserCreationForm):
    class Meta:
        model = Member
        fields = ["username", "first_name", "last_name", "email", "phone", "campus"]


class MemberProfileForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ["first_name", "last_name", "email", "phone", "campus",
                  "date_of_birth", "address"]
        widgets = {"address": forms.Textarea(attrs={"rows": 3})}