from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Doctor


class DoctorListView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = "doctors/doctor_list.html"
    context_object_name = "doctors"

    def get_queryset(self):
        qs = Doctor.objects.all()
        speciality = self.request.GET.get("speciality")
        if speciality:
            qs = qs.filter(speciality=speciality)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["specialities"] = Doctor.SPECIALITY_CHOICES
        context["selected_speciality"] = self.request.GET.get("speciality", "")
        return context


class DoctorDetailView(LoginRequiredMixin, DetailView):
    model = Doctor
    template_name = "doctors/doctor_detail.html"
    context_object_name = "doctor"
    slug_field = "doctor_id"
    slug_url_kwarg = "doctor_id"
