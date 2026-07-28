from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    ROLE_CHOICES = (
        ('student', 'Student'),
        ('mess_admin', 'Mess Admin'),
        ('warden', 'Warden'),
        ('committee', 'Mess Committee'),
        ('super_admin', 'Super Admin'),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='student'
    )

    def __str__(self):
        return self.username


class StudentProfile(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('inactive', 'Inactive'),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )

    enrollment_no = models.CharField(
        max_length=20,
        unique=True
    )

    branch = models.CharField(
        max_length=100
    )

    year = models.PositiveIntegerField()

    hostel_name = models.CharField(
        max_length=100
    )

    hostel_block = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    room_number = models.CharField(
        max_length=20
    )

    phone = models.CharField(
        max_length=15
    )

    admission_slip = models.FileField(
        upload_to='admission_slips/'
    )

    verification_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    rejection_reason = models.TextField(
        blank=True,
        null=True
    )

    verified_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='verified_students'
    )

    verified_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.user.get_full_name() or self.user.username