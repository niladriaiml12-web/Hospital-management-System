from django.contrib import admin
from .models import Bill


@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ("bill_number", "patient", "bill_type", "amount", "tax_amount", "total_amount", "status")
    list_filter = ("status", "bill_type")
    search_fields = ("bill_number", "patient__first_name")
