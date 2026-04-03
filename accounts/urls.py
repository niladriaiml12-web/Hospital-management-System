from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("", views.CustomLoginView.as_view(), name="home"),
    path("login/", views.CustomLoginView.as_view(), name="login"),
    path("logout/", views.CustomLogoutView.as_view(), name="logout"),
    path("register/patient/", views.PatientRegisterView.as_view(), name="patient_register"),
    path("register/doctor/", views.DoctorRegisterView.as_view(), name="doctor_register"),
    path("dashboard/", views.DashboardView.as_view(), name="dashboard"),
]
