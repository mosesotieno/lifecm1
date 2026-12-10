from django.contrib import admin
from .models import SiteSettings, Campus, Ministry, ServiceTime, StaffMember, ContactMessage


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()


class ServiceTimeInline(admin.TabularInline):
    model = ServiceTime
    extra = 1


class MinistryInline(admin.TabularInline):
    model = Ministry
    extra = 0
    prepopulated_fields = {"slug": ("name",)}


class StaffInline(admin.TabularInline):
    model = StaffMember
    extra = 0


@admin.register(Campus)
class CampusAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    list_display = ("name", "is_main", "is_active")
    inlines = [ServiceTimeInline, MinistryInline, StaffInline]


@admin.register(Ministry)
class MinistryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    list_display = ("name", "campus", "is_active")


@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "campus")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "subject", "created_at", "is_read")
    list_filter = ("is_read",)