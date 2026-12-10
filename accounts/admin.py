from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Member


@admin.register(Member)
class MemberAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Church Info", {"fields": ("phone", "campus", "date_of_birth", "address")}),
    )
    list_display = ("username", "email", "first_name", "last_name", "campus", "is_staff")