from django.db import models
from accounts.models import User


class Feedback(models.Model):

    MEAL_CHOICES = (
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
    )

    RATING_CHOICES = (
        ('very_good', 'Very Good'),
        ('good', 'Good'),
        ('bad', 'Bad'),
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="feedbacks"
    )

    date = models.DateField(
        auto_now_add=True
    )

    meal_type = models.CharField(
        max_length=20,
        choices=MEAL_CHOICES
    )

    # Student khud likhega aaj kya khaya
    food_name = models.CharField(
        max_length=200
    )

    rating = models.CharField(
        max_length=20,
        choices=RATING_CHOICES
    )

    # Sirf Bad rating par fill hoga
    reason = models.TextField(
        blank=True,
        null=True
    )

    comment = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ("student", "date", "meal_type")

    def __str__(self):
        return f"{self.student.username} - {self.meal_type} - {self.date}"
        