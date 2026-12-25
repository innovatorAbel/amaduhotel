from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from apps.accounts.models import User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ("username", "email", "full_name", "role", "is_active", "is_staff")
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("username", "email", "full_name")
    fieldsets = (
        *DjangoUserAdmin.fieldsets,
        ("Amadu Hotel Staff Profile", {"fields": ("full_name", "role")}),
    )
    add_fieldsets = (
        *DjangoUserAdmin.add_fieldsets,
        ("Amadu Hotel Staff Profile", {"fields": ("email", "full_name", "role")}),
    )
