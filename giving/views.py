from decimal import Decimal, InvalidOperation

from django.conf import settings
from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View

from .models import Donation, DonationPurpose
from .forms import DonationForm
from . import mpesa


def donate(request):
    purposes = DonationPurpose.objects.filter(is_active=True)
    if request.method == "POST":
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.status = "PENDING"
            donation.save()

            # Normalise phone to 2547XXXXXXXX
            phone = donation.phone_number.strip().replace("+", "").replace(" ", "")
            if phone.startswith("0"):
                phone = "254" + phone[1:]
            elif phone.startswith("7") or phone.startswith("1"):
                phone = "254" + phone

            # If M-Pesa not configured yet, mark donation as a manual pledge
            if not settings.MPESA_CONSUMER_KEY:
                donation.result_desc = "M-Pesa not configured. Manual pledge recorded."
                donation.save()
                messages.info(request, "Pledge recorded. M-Pesa credentials not set — staff will follow up.")
                return redirect("giving:thank_you", reference=donation.reference)

            try:
                resp = mpesa.stk_push(
                    phone=phone,
                    amount=int(donation.amount),
                    account_ref=str(donation.reference)[:12],
                    description="LifeCM Donation",
                )
                donation.checkout_request_id = resp.get("CheckoutRequestID", "")
                donation.merchant_request_id = resp.get("MerchantRequestID", "")
                donation.save()
                messages.success(request, "Check your phone and enter your M-Pesa PIN to complete.")
                return redirect("giving:pending", reference=donation.reference)
            except Exception as e:
                donation.status = "FAILED"
                donation.result_desc = str(e)
                donation.save()
                messages.error(request, "We couldn't reach M-Pesa. Please try again or give in person.")
                return redirect("giving:donate")
    else:
        form = DonationForm()

    return render(request, "giving/donate.html", {"form": form, "purposes": purposes})


def pending(request, reference):
    donation = get_object_or_404(Donation, reference=reference)
    return render(request, "giving/pending.html", {"donation": donation})


def thank_you(request, reference):
    donation = get_object_or_404(Donation, reference=reference)
    return render(request, "giving/thank_you.html", {"donation": donation})


@csrf_exempt
def mpesa_callback(request):
    """
    Receives async callbacks from Safaricom after STK push.
    Configure your MPESA_CALLBACK_URL to point here.
    """
    import json
    if request.method != "POST":
        return JsonResponse({"ResultCode": 1, "ResultDesc": "Rejected"})

    data = json.loads(request.body or "{}")
    stk = data.get("Body", {}).get("stkCallback", {})
    checkout_id = stk.get("CheckoutRequestID")
    result_code = stk.get("ResultCode")
    result_desc = stk.get("ResultDesc", "")

    try:
        donation = Donation.objects.get(checkout_request_id=checkout_id)
    except Donation.DoesNotExist:
        return JsonResponse({"ResultCode": 0, "ResultDesc": "Accepted"})

    if result_code == 0:
        meta = {i["Name"]: i.get("Value") for i in stk.get("CallbackMetadata", {}).get("Item", [])}
        donation.status = "SUCCESS"
        donation.mpesa_receipt = str(meta.get("MpesaReceiptNumber", ""))
        donation.amount = Decimal(str(meta.get("Amount", donation.amount)))
    else:
        donation.status = "FAILED"
    donation.result_desc = result_desc
    donation.save()

    return JsonResponse({"ResultCode": 0, "ResultDesc": "Accepted"})