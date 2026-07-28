from django import forms
from .models import Feedback


class FeedbackForm(forms.ModelForm):

    class Meta:
        model = Feedback

        fields = [
            "meal_type",
            "food_name",
            "rating",
            "reason",
            "comment",
        ]

        widgets = {

            "meal_type": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "food_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "What are you eating today?"
                }
            ),

            "rating": forms.Select(
                attrs={
                    "class": "form-select",
                    "id": "rating"
                }
            ),

            "reason": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Enter reason if you selected Bad"
                }
            ),

            "comment": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Any Suggestions (Optional)"
                }
            ),

        }