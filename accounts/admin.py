from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "email", "user_type", "is_verified", "is_staff")
    list_filter = ("user_type", "is_verified", "is_staff")
    fieldsets = UserAdmin.fieldsets + (
        ("HMS Profile", {"fields": ("user_type", "phone", "is_verified")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("HMS Profile", {"fields": ("user_type", "phone")}),
    )
