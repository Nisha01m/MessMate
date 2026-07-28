from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import StudentRegistrationForm
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .forms import StudentRegistrationForm, LoginForm, EditProfileForm
from django.utils import timezone
from django.shortcuts import get_object_or_404
from leave.models import LeaveRequest
from django.utils import timezone


def student_register(request):

    if request.method == 'POST':

        form = StudentRegistrationForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Registration Successful. Please wait for Warden Approval."
            )

            return redirect('register')

        else:
            print(form.errors)

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )
    
    
def user_login(request):

    # if request.user.is_authenticated:
        # return redirect('dashboard')

    if request.method == "POST":

        form = LoginForm(request, data=request.POST)

        if form.is_valid():

            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:

                # Student Verification Check
                if user.role == "student":

                    profile = user.student_profile

                    if not profile.is_verified:
                        messages.error(
                            request,
                            "Your account is waiting for Warden Approval."
                        )
                        return redirect("login")

                login(request, user)

                # Role Based Redirect
                if user.role == "student":
                    return redirect("student_dashboard")

                elif user.role == "mess_admin":
                    return redirect("mess_admin_dashboard")

                elif user.role == "warden":
                    return redirect("warden_dashboard")

                elif user.role == "committee":
                    return redirect("committee_dashboard")

                elif user.role == "super_admin":
                    return redirect("super_admin_dashboard")

    else:
        form = LoginForm()

    return render(
        request,
        "accounts/login.html",
        {"form": form}
    )
from django.utils import timezone
from leave.models import LeaveRequest

@login_required
def warden_dashboard(request):

    if request.user.role != "warden":
        messages.error(request, "Access Denied!")
        return redirect("login")

    # -------------------------------
    # Student Verification Summary
    # -------------------------------

    pending_students = StudentProfile.objects.filter(
        verification_status="pending"
    )

    approved_students = StudentProfile.objects.filter(
        verification_status="approved"
    )

    rejected_students = StudentProfile.objects.filter(
        verification_status="rejected"
    )

    # -------------------------------
    # Leave Summary
    # -------------------------------

    today = timezone.now().date()

    pending_leaves = LeaveRequest.objects.filter(
        status="pending"
    )

    approved_leaves = LeaveRequest.objects.filter(
        status="approved"
    )

    rejected_leaves = LeaveRequest.objects.filter(
        status="rejected"
    )

    # Students currently on leave
    students_on_leave = LeaveRequest.objects.filter(
        status="approved",
        from_date__lte=today,
        to_date__gte=today
    )

    context = {

        # Student Verification
        "students": pending_students,

        "total_students": StudentProfile.objects.count(),

        "pending_count": pending_students.count(),

        "approved_count": approved_students.count(),

        "rejected_count": rejected_students.count(),

        # Pending Leave Requests
        "leaves": pending_leaves,

        # Leave Summary
        "pending_leave_count": pending_leaves.count(),

        "approved_leave_count": approved_leaves.count(),

        "rejected_leave_count": rejected_leaves.count(),

        "students_on_leave_count": students_on_leave.count(),

        "students_on_leave": students_on_leave,

    }

    return render(
        request,
        "warden/dashboard.html",
        context
    )
    
@login_required
def approve_student(request, id):

    if request.user.role != "warden":
        messages.error(request, "Access Denied")
        return redirect("login")

    student = get_object_or_404(
        StudentProfile,
        id=id
    )

    student.verification_status = "approved"
    student.is_verified = True
    student.verified_by = request.user
    student.verified_at = timezone.now()

    student.save()

    messages.success(
        request,
        "Student Approved Successfully."
    )

    return redirect("warden_dashboard")
@login_required
def reject_student(request, id):

    if request.user.role != "warden":
        messages.error(request, "Access Denied")
        return redirect("login")

    student = get_object_or_404(
        StudentProfile,
        id=id
    )

    student.verification_status = "rejected"
    student.is_verified = False
    student.verified_by = request.user
    student.verified_at = timezone.now()

    student.save()

    messages.success(
        request,
        "Student Rejected."
    )

    return redirect("warden_dashboard")
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import StudentProfile


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from leave.models import LeaveRequest
from feedback.models import Feedback


@login_required
def student_dashboard(request):

    if request.user.role != "student":
        messages.error(request, "Access Denied!")
        return redirect("login")

    profile = request.user.student_profile

    # Today's Date
    today = timezone.now().date()

    # Check Approved Leave
    leave = LeaveRequest.objects.filter(
        student=request.user,
        status="approved",
        from_date__lte=today,
        to_date__gte=today
    ).first()

    feedbacks = Feedback.objects.filter(
        student=request.user
    ).order_by("-date", "-created_at")

    context = {
        "profile": profile,
        "leave": leave,
        "feedbacks": feedbacks,
    }

    return render(
        request,
        "student/dashboard.html",
        context
    )

from django.contrib.auth import logout

def user_logout(request):
    logout(request)
    return redirect("login")


def home(request):
    return render(request, "home.html")

def about(request):
    return render(request, "about.html")

@login_required
def edit_profile(request):

    profile = StudentProfile.objects.get(
        user=request.user
    )


    if request.method == "POST":

        form = EditProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Profile updated successfully."
            )

            return redirect(
                "student_dashboard"
            )


    else:

        form = EditProfileForm(
            instance=profile
        )


    return render(
        request,
        "accounts/edit_profile.html",
        {
            "form": form
        }
    )
