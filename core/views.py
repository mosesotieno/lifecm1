from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Campus, Ministry, StaffMember
from .forms import ContactForm
from sermons.models import Sermon
from events.models import Event


def home(request):
    context = {
        "campuses": Campus.objects.filter(is_active=True),
        "ministries": Ministry.objects.filter(is_active=True)[:6],
        "recent_sermons": Sermon.objects.all()[:3],
        "upcoming_events": Event.objects.upcoming()[:4],
    }
    return render(request, "core/home.html", context)


def about(request):
    return render(request, "core/about.html", {
        "campuses": Campus.objects.filter(is_active=True),
        "staff": StaffMember.objects.select_related("campus")[:12],
    })


def campus_list(request):
    return render(request, "core/campus_list.html", {
        "campuses": Campus.objects.filter(is_active=True)
    })


def campus_detail(request, slug):
    campus = get_object_or_404(Campus, slug=slug, is_active=True)
    return render(request, "core/campus_detail.html", {
        "campus": campus,
        "service_times": campus.service_times.all(),
        "staff": campus.staff.all(),
        "ministries": campus.ministries.filter(is_active=True),
    })


def ministry_list(request):
    return render(request, "core/ministry_list.html", {
        "ministries": Ministry.objects.filter(is_active=True).select_related("campus")
    })


def ministry_detail(request, slug):
    ministry = get_object_or_404(Ministry, slug=slug, is_active=True)
    return render(request, "core/ministry_detail.html", {"ministry": ministry})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! We'll be in touch shortly.")
            return redirect("core:contact")
    else:
        form = ContactForm()
    return render(request, "core/contact.html", {"form": form})