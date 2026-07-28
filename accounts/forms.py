from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, StudentProfile



class StudentRegistrationForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter First Name'
        })
    )

    last_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Last Name'
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Email'
        })
    )

    enrollment_no = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Enrollment Number'
        })
    )

    branch = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Branch'
        })
    )

    year = forms.IntegerField(
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Year'
        })
    )

    hostel_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Hostel Name'
        })
    )

    hostel_block = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Hostel Block'
        })
    )

    room_number = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Room Number'
        })
    )

    phone = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Phone Number'
        })
    )

    admission_slip = forms.FileField(
        widget=forms.FileInput(attrs={
            'class': 'form-control'
        })
    )

    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Password'
        })
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        })
    )

    class Meta:
        model = User
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2',
        )

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Username'
            }),
        }

    def save(self, commit=True):
        user = super().save(commit=False)

        user.username = self.cleaned_data['username']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        user.role = 'student'

        if commit:
            user.save()

            StudentProfile.objects.create(
                user=user,
                enrollment_no=self.cleaned_data['enrollment_no'],
                branch=self.cleaned_data['branch'],
                year=self.cleaned_data['year'],
                hostel_name=self.cleaned_data['hostel_name'],
                hostel_block=self.cleaned_data['hostel_block'],
                room_number=self.cleaned_data['room_number'],
                phone=self.cleaned_data['phone'],
                admission_slip=self.cleaned_data['admission_slip'],
            )

        return user
    
    
from django.contrib.auth.forms import AuthenticationForm


class LoginForm(AuthenticationForm):

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Username'
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Password'
        })
    )



class EditProfileForm(forms.ModelForm):

    class Meta:

        model = StudentProfile

        fields = [
            "branch",
            "year",
            "hostel_name",
            "hostel_block",
            "room_number",
            "phone",
        ]


        widgets = {

            "branch": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Branch"
                }
            ),


            "year": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Year"
                }
            ),


            "hostel_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Hostel Name"
                }
            ),


            "hostel_block": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Hostel Block"
                }
            ),


            "room_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Room Number"
                }
            ),


            "phone": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Phone Number"
                }
            ),
        }