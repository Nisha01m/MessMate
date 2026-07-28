from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, StudentProfile


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        'username',
        'email',
        'role',
        'is_active',
        'is_staff',
    )

    list_filter = (
        'role',
        'is_active',
        'is_staff',
    )

    fieldsets = UserAdmin.fieldsets + (
        ('Role Information', {
            'fields': ('role',)
        }),
    )


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'enrollment_no',
        'branch',
        'room_number',
        'verification_status',
    )

    list_filter = (
        'verification_status',
        'branch',
        'year',
    )

    search_fields = (
        'user__username',
        'enrollment_no',
        'phone',
    )