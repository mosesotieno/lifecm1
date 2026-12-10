from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect

from .forms import MemberSignupForm, MemberProfileForm


class MemberLoginView(LoginView):
    template_name = "accounts/login.html"


class MemberLogoutView(LogoutView):
    pass


def signup(request):
    if request.method == "POST":
        form = MemberSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to LifeCM!")
            return redirect("accounts:dashboard")
    else:
        form = MemberSignupForm()
    return render(request, "accounts/signup.html", {"form": form})


@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")


@login_required
def profile(request):
    if request.method == "POST":
        form = MemberProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("accounts:profile")
    else:
        form = MemberProfileForm(instance=request.user)
    return render(request, "accounts/profile.html", {"form": form})