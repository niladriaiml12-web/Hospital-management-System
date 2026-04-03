from django.views.generic import ListView, CreateView, DetailView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from .models import Appointment
from .forms import AppointmentForm, AppointmentStatusForm


class BookAppointmentView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/book_appointment.html"
    success_url = reverse_lazy("appointments:my_appointments")

    def form_valid(self, form):
        if hasattr(self.request.user, "patient"):
            form.instance.patient = self.request.user.patient
        return super().form_valid(form)


class MyAppointmentsView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = "appointments/my_appointments.html"
    context_object_name = "appointments"

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, "patient"):
            return user.patient.appointments.select_related("doctor").order_by("-appointment_date")
        elif hasattr(user, "doctor"):
            return user.doctor.appointments.select_related("patient").order_by("-appointment_date")
        return Appointment.objects.all().select_related("patient", "doctor").order_by("-appointment_date")


class AppointmentDetailView(LoginRequiredMixin, DetailView):
    model = Appointment
    template_name = "appointments/appointment_detail.html"
    context_object_name = "appointment"


class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentStatusForm
    template_name = "appointments/appointment_update.html"
    success_url = reverse_lazy("appointments:my_appointments")
