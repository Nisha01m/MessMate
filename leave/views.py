from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import LeaveRequest

from .forms import LeaveRequestForm


@login_required
def apply_leave(request):

    if request.user.role != "student":
        messages.error(request, "Only students can apply for leave.")
        return redirect("login")

    if request.method == "POST":

        form = LeaveRequestForm(request.POST)

        if form.is_valid():

            leave = form.save(commit=False)

            leave.student = request.user

            leave.save()

            messages.success(
                request,
                "Leave Request Submitted Successfully."
            )

            return redirect("student_dashboard")

    else:

        form = LeaveRequestForm()

    return render(
        request,
        "leave/apply_leave.html",
        {
            "form": form
        }
    )

# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages

# from .models import LeaveRequest


# @login_required
# def pending_leave_requests(request):

#     if request.user.role != "warden":
#         messages.error(request, "Access Denied")
#         return redirect("login")


#     leaves = LeaveRequest.objects.filter(
#         status="pending"
#     )


#     return render(
#         request,
#         "accounts/warden_dashboard.html",
#         {
#             "leaves": leaves
#         }
#     )



@login_required
def approve_leave(request, id):

    if request.user.role != "warden":
        messages.error(request, "Access Denied")
        return redirect("login")


    leave = get_object_or_404(
        LeaveRequest,
        id=id
    )


    leave.status = "approved"
    leave.approved_by = request.user
    leave.save()


    messages.success(
        request,
        "Leave Approved Successfully"
    )

    return redirect("warden_dashboard")



@login_required
def reject_leave(request, id):

    if request.user.role != "warden":
        messages.error(request, "Access Denied")
        return redirect("login")


    leave = get_object_or_404(
        LeaveRequest,
        id=id
    )


    leave.status = "rejected"
    leave.approved_by = request.user
    leave.save()


    messages.success(
        request,
        "Leave Rejected"
    )

    return redirect("warden_dashboard")