from django.shortcuts import render, redirect
from .models import Payment


def payment_list(request):
    payments = ""
    context = {"payments": payments}
    return render(request, "payments/payments_list.html", context)


def payment_create(request):
    contect = {"form": []}
    return render(
        request,
        "payments/payments_form.html",
    )
