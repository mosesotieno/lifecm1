"""
Lightweight Safaricom Daraja API client for M-Pesa STK Push.
Set MPESA_* values in .env to go live. See:
  https://developer.safaricom.co.ke/
"""
import base64
import datetime
import requests
from django.conf import settings


def _base_url():
    return ("https://sandbox.safaricom.co.ke"
            if settings.MPESA_ENV == "sandbox"
            else "https://api.safaricom.co.ke")


def get_access_token() -> str:
    url = f"{_base_url()}/oauth/v1/generate?grant_type=client_credentials"
    r = requests.get(url, auth=(settings.MPESA_CONSUMER_KEY, settings.MPESA_CONSUMER_SECRET), timeout=30)
    r.raise_for_status()
    return r.json()["access_token"]


def _password_and_timestamp():
    ts = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    raw = f"{settings.MPESA_SHORTCODE}{settings.MPESA_PASSKEY}{ts}".encode()
    return base64.b64encode(raw).decode(), ts


def stk_push(phone: str, amount: int, account_ref: str, description: str) -> dict:
    token = get_access_token()
    password, timestamp = _password_and_timestamp()
    payload = {
        "BusinessShortCode": settings.MPESA_SHORTCODE,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": int(amount),
        "PartyA": phone,
        "PartyB": settings.MPESA_SHORTCODE,
        "PhoneNumber": phone,
        "CallBackURL": settings.MPESA_CALLBACK_URL,
        "AccountReference": account_ref,
        "TransactionDesc": description,
    }
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{_base_url()}/mpesa/stkpush/v1/processrequest",
                      json=payload, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()