from django.shortcuts import render, redirect
from .models import Payment
from .forms import PaymentForm

def payment_list(request):
    payments = ""
    context = {"payments": payments}
    return render(request, "payments/payments_list.html", context)


def payment_create(request):
    if request.method=="POST":
        form= PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect ("payments_list")
    else:
        form=PaymentForm()
        
    context = {"form":form}
    return render(
        request,
        "payments/payments_form.html",context
    )

