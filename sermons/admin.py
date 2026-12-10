from django.contrib import admin
from .models import Speaker, Series, Sermon


@admin.register(Speaker)
class SpeakerAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Series)
class SeriesAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ("title",)


@admin.register(Sermon)
class SermonAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ("title", "speaker", "date_preached", "is_featured")
    list_filter = ("is_featured", "series", "speaker")
    search_fields = ("title", "scripture", "summary")
    date_hierarchy = "date_preached"