from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.core.exceptions import PermissionDenied
from .models import TableBooking, CustomUser
from django import forms

# Form wrappers using standard Bootstrap styles
class TableBookingForm(forms.ModelForm):
    class Meta:
        model = TableBooking
        fields = ['customer_name', 'email', 'phone_number', 'number_of_guests', 'booking_date', 'booking_time', 'special_requests']
        widgets = {
            'customer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'number_of_guests': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'booking_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'special_requests': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class StatusUpdateForm(forms.ModelForm):
    class Meta:
        model = TableBooking
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

# Form class extension to safely handle custom database user models
class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('email',)

# USER MANAGEMENT: Signup logic
def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'customer' # Explicitly updates choice values inside the DB cell row
            user.save()
            login(request, user)  
            return redirect('booking:dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

# CREATE View
def book_table_view(request):
    if request.method == 'POST':
        form = TableBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            if request.user.is_authenticated:
                booking.user = request.user
            booking.save()
            return redirect('booking:dashboard')
    else:
        form = TableBookingForm()
    return render(request, 'booking/book_table.html', {'form': form})

# READ View + Reports / Dashboard Module with Role Access Rules
@login_required(login_url='/login/')
def customer_dashboard_view(request):
    # Evaluates our new role values to provide dashboard statistics calculations
    if request.user.role in ['admin', 'staff'] or request.user.is_superuser:
        bookings = TableBooking.objects.all().order_by('-booking_date')
        role_label = "Admin" if request.user.role == 'admin' or request.user.is_superuser else "Staff"
        
        # Dashboard Module calculation arrays
        metrics = {
            'total': bookings.count(),
            'pending': bookings.filter(status='Pending').count(),
            'confirmed': bookings.filter(status='Confirmed').count(),
        }
    else:
        bookings = TableBooking.objects.filter(user=request.user).order_by('-booking_date')
        role_label = "Customer"
        metrics = None

    return render(request, 'booking/dashboard.html', {'bookings': bookings, 'role_label': role_label, 'metrics': metrics})

# UPDATE View
@login_required(login_url='/login/')
def update_booking_view(request, pk):
    booking = get_object_or_404(TableBooking, pk=pk)
    
    if not (request.user.role in ['admin', 'staff'] or request.user.is_superuser or booking.user == request.user):
        raise PermissionDenied

    if request.user.role in ['admin', 'staff'] or request.user.is_superuser:
        form = StatusUpdateForm(request.POST or None, instance=booking)
    else:
        form = TableBookingForm(request.POST or None, instance=booking)

    if request.method == 'POST' and form.is_valid():
        updated_booking = form.save(commit=False)
        if request.user.role in ['admin', 'staff'] or request.user.is_superuser:
            updated_booking.managed_by = request.user
        updated_booking.save()
        return redirect('booking:dashboard')

    return render(request, 'booking/book_table.html', {'form': form, 'is_update': True})

# DELETE View
@login_required(login_url='/login/')
def delete_booking_view(request, pk):
    booking = get_object_or_404(TableBooking, pk=pk)
    
    if not (request.user.role in ['admin', 'staff'] or request.user.is_superuser or booking.user == request.user):
        raise PermissionDenied

    if request.method == 'POST':
        booking.delete()
        return redirect('booking:dashboard')
        
    return render(request, 'booking/booking_confirm_delete.html', {'booking': booking})
