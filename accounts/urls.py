from django.urls import path
from . import views

urlpatterns = [
      path(
        'register/',
        views.student_register,
        name='register'
    ),
      path(
    'login/',
    views.user_login,
    name='login'
),
    path(
    "edit-profile/",
    views.edit_profile,
    name="edit_profile"
),
path(
    "warden/dashboard/",
    views.warden_dashboard,
    name="warden_dashboard"
),
path(
    "approve-student/<int:id>/",
    views.approve_student,
    name="approve_student"
),

path(
    "reject-student/<int:id>/",
    views.reject_student,
    name="reject_student"
),
path(
    "student/dashboard/",
    views.student_dashboard,
    name="student_dashboard",
),
path("logout/", views.user_logout, name="logout"),


 path("", views.home, name="home"),
 path("about/", views.about, name="about"),

    # path('login/', views.login ,name = 'login'),
    # path('logout/', views.logout ,name = 'logout'),
]