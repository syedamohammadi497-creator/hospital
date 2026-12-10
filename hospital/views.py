

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Doctor
from .forms import AppointmentForm


def home(request):

    doctors = Doctor.objects.filter(
        available=True
    )[:3]

    return render(
        request,
        'hospital/home.html',
        {'doctors': doctors}
    )


def about(request):

    return render(
        request,
        'hospital/about.html'
    )


def doctors(request):

    doctor_list = Doctor.objects.filter(
        available=True
    )

    return render(
        request,
        'hospital/doctors.html',
        {'doctors': doctor_list}
    )


def services(request):

    return render(
        request,
        'hospital/services.html'
    )


def contact(request):

    return render(
        request,
        'hospital/contact.html'
    )


def booking(request):

    if request.method == 'POST':

        form = AppointmentForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Your appointment request has been submitted successfully!'
            )

            return redirect('booking')

    else:

        form = AppointmentForm()

    return render(
        request,
        'hospital/booking.html',
        {'form': form}
    )