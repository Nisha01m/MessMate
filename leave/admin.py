from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import LeaveRequest


@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "from_date",
        "to_date",
        "status",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "student__username",
    )