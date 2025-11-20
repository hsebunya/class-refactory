from django.shortcuts import render,redirect
from django.contrib.auth import login, logout 
from .forms import StaffForm, StaffAuthenticationForm


# Create your views here.
#Model(forms.py) Views Templates (MVT)

def register_staff(request):
    if request.method == "POST":
        form=StaffForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect ("/")
    else:
        form=StaffForm()
    return render(request, "staff/register_staff.html", {"form": form})
def login_user(request):
    if request.method == "POST":
        form = StaffAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            #login the user
            user = form.get_user()
            login(request,user)
            redirect("room_list")
        else:
            form=StaffAuthenticationForm
        return render(request, "staff/login.html", {"form": form})
    
def logout_user (request):
    logout(request)
    redirect("/")