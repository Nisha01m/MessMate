from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages


@login_required
def dashboard(request):

    if request.user.role != "mess_admin":

        messages.error(
            request,
            "Access Denied"
        )

        return redirect("login")

    return render(
        request,
        "mess_admin/dashboard.html"
    )