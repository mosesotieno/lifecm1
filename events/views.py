from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from django.core.paginator import Paginator

from .models import Event
from .forms import EventRegistrationForm


def event_list(request):
    qs = Event.objects.upcoming().select_related("campus", "category")
    paginator = Paginator(qs, 12)
    page = paginator.get_page(request.GET.get("page"))
    return render(request, "events/list.html", {"page_obj": page, "events": page.object_list})


def event_past(request):
    qs = Event.objects.past().select_related("campus")
    return render(request, "events/past.html", {"events": qs})


def event_detail(request, slug):
    event = get_object_or_404(Event.objects.select_related("campus", "category"), slug=slug)
    form = None
    if event.requires_registration and not event.is_past:
        if request.method == "POST":
            form = EventRegistrationForm(request.POST)
            if form.is_valid():
                reg = form.save(commit=False)
                reg.event = event
                reg.save()
                messages.success(request, "You're registered! Check your email for details.")
                return redirect(event.get_absolute_url())
        else:
            form = EventRegistrationForm()
    return render(request, "events/detail.html", {"event": event, "form": form})