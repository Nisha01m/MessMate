from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from .models import Feedback
from .forms import FeedbackForm
from leave.models import LeaveRequest


@login_required
def give_feedback(request):

    # Only student can give feedback
    if request.user.role != "student":
        messages.error(request, "Access Denied")
        return redirect("login")


    today = timezone.now().date()

    # Which meal button was clicked
    meal = request.GET.get("meal")


    # Check Leave
    leave = LeaveRequest.objects.filter(
        student=request.user,
        status="approved",
        from_date__lte=today,
        to_date__gte=today
    ).exists()


    if leave:
        messages.error(
            request,
            "You are currently on approved leave. Feedback is disabled."
        )
        return redirect("student_dashboard")



    if request.method == "POST":

        form = FeedbackForm(request.POST)


        if form.is_valid():

            feedback = form.save(commit=False)

            feedback.student = request.user

            # Set meal and date automatically
            feedback.meal_type = meal
            feedback.date = today


            # Check duplicate feedback
            already_feedback = Feedback.objects.filter(
                student=request.user,
                date=today,
                meal_type=meal
            ).exists()


            if already_feedback:

                messages.error(
                    request,
                    "You have already submitted feedback for this meal today."
                )

                return redirect("student_dashboard")



            # Save feedback
            feedback.save()


            messages.success(
                request,
                "Feedback Submitted Successfully."
            )


            return redirect("student_dashboard")



    else:

        form = FeedbackForm(
            initial={
                "meal_type": meal
            }
        )


        # Disable meal selection
        form.fields["meal_type"].widget.attrs["style"] = (
            "pointer-events:none;background:#e9ecef;"
        )



    return render(
        request,
        "feedback/give_feedback.html",
        {
            "form": form,
            "meal": meal,
        }
    )