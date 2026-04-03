from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
import uuid
from .models import Bill
from .forms import BillForm


class BillListView(LoginRequiredMixin, ListView):
    model = Bill
    template_name = "billing/bill_list.html"
    context_object_name = "bills"

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, "patient"):
            return user.patient.bills.select_related("appointment").order_by("-created_at")
        return Bill.objects.all().select_related("patient").order_by("-created_at")


class BillCreateView(LoginRequiredMixin, CreateView):
    model = Bill
    form_class = BillForm
    template_name = "billing/bill_form.html"
    success_url = reverse_lazy("billing:list")

    def form_valid(self, form):
        # Auto-generate bill number
        form.instance.bill_number = f"BILL-{uuid.uuid4().hex[:8].upper()}"
        return super().form_valid(form)


class BillDetailView(LoginRequiredMixin, DetailView):
    model = Bill
    template_name = "billing/bill_detail.html"
    context_object_name = "bill"
