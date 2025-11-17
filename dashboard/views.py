from django.shortcuts import render

# Create your views here.
def dashboardPage(request):
    return render(request,"dashboard_list.html")
def dashboard_list(request):
    return render(request,"dashboard_list.html")
