from django.db import models
from django.urls import reverse
from django.utils import timezone


class EventCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "Event Categories"

    def __str__(self):
        return self.name


class EventQuerySet(models.QuerySet):
    def upcoming(self):
        return self.filter(start_time__gte=timezone.now()).order_by("start_time")

    def past(self):
        return self.filter(end_time__lt=timezone.now()).order_by("-start_time")


class Event(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(EventCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="events")
    campus = models.ForeignKey("core.Campus", on_delete=models.CASCADE, related_name="events")
    description = models.TextField()
    image = models.ImageField(upload_to="events/", blank=True, null=True)
    location = models.CharField(max_length=255)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    is_featured = models.BooleanField(default=False)
    requires_registration = models.BooleanField(default=False)
    registration_deadline = models.DateTimeField(null=True, blank=True)

    objects = EventQuerySet.as_manager()

    class Meta:
        ordering = ["start_time"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("events:detail", args=[self.slug])

    @property
    def is_past(self):
        return self.end_time < timezone.now()


class EventRegistration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="registrations")
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("event", "email")

    def __str__(self):
        return f"{self.name} → {self.event.title}"