from django.urls import path
from . import views

app_name = "appointments"

urlpatterns = [
    path("book/", views.BookAppointmentView.as_view(), name="book"),
    path("", views.MyAppointmentsView.as_view(), name="my_appointments"),
    path("<int:pk>/", views.AppointmentDetailView.as_view(), name="detail"),
    path("<int:pk>/update/", views.AppointmentUpdateView.as_view(), name="update"),
]
