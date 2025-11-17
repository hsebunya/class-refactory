from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboardPage, name="dashbord"),
    path("list", views.dashboard_list, name= "dashboard_list"),
]
