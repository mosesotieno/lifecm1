from django.contrib import admin
from .models import Donation, DonationPurpose


@admin.register(DonationPurpose)
class DonationPurposeAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("phone_number", "amount", "status", "purpose", "created_at")
    list_filter = ("status", "purpose")
    search_fields = ("phone_number", "mpesa_receipt", "donor_name")
    readonly_fields = ("reference", "checkout_request_id", "merchant_request_id",
                       "mpesa_receipt", "created_at", "updated_at")