from django import forms

from .models import Appointment


class AppointmentForm(forms.ModelForm):

    class Meta:

        model = Appointment

        fields = [
            'patient_name',
            'phone',
            'email',
            'doctor',
            'appointment_date',
            'appointment_time',
            'message'
        ]

        widgets = {

            'patient_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your full name'
                }
            ),

            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter phone number'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter email'
                }
            ),

            'doctor': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'appointment_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),

            'appointment_time': forms.TimeInput(
                attrs={
                    'class': 'form-control',
                    'type': 'time'
                }
            ),

            'message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Describe your concern'
                }
            ),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                "Enter a valid 10-digit mobile number."
            )

        return phone

    def clean_appointment_date(self):
        from datetime import date

        appointment_date = self.cleaned_data['appointment_date']

        if appointment_date < date.today():
            raise forms.ValidationError(
                "Please select today or a future date."
            )

        return appointment_date