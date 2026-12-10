

# Register your models here.
from django.contrib import admin

from .models import Doctor, Appointment


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'specialization',
        'qualification',
        'experience',
        'available'
    )

    search_fields = ('name', 'specialization')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'patient_name',
        'phone',
        'doctor',
        'appointment_date',
        'appointment_time',
        'status'
    )

    list_filter = ('status', 'appointment_date')

    search_fields = ('patient_name', 'phone')