from django.urls import path
from . import views

app_name = "patients"

urlpatterns = [
    path("", views.PatientListView.as_view(), name="list"),
    path("<str:patient_id>/", views.PatientDetailView.as_view(), name="detail"),
    path("<str:patient_id>/history/add/", views.MedicalHistoryCreateView.as_view(), name="add_history"),
]
