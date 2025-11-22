from django.shortcuts import render
from django.http import JsonResponse
from .tasks import store_phone_number
from .utils import rate_limit

# def landing(request):
#     return render(request, "landing.html")
# def submit_phone(request):
#     phone = request.POST.get("phone")
#
#     if not phone or len(phone) > 15 or not phone.isdigit():
#         return JsonResponse({"error": "شماره نامعتبر است"}, status=400)
#
#     # simple rate limit
#     ip = request.META.get("REMOTE_ADDR")
#     if not rate_limit(ip):
#         return JsonResponse({"error": "Too many requests"}, status=429)
#
#     store_phone_number.delay(phone)
#     return JsonResponse({"message": "شماره شما با موفقیت ثبت شد"})


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0].strip()
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def landing(request):
    return render(request, "landing.html")

def submit_phone(request):
    phone = request.POST.get("phone")

    if not phone or len(phone) > 15 or not phone.isdigit():
        return JsonResponse({"error": "شماره نامعتبر است"}, status=400)

    ip = get_client_ip(request)
    if not rate_limit(ip):
        return JsonResponse({"error": "Too many requests"}, status=429)

    store_phone_number.delay(phone)
    return JsonResponse({"message": "شماره شما با موفقیت ثبت شد"})
