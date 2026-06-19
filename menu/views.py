from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.exceptions import PermissionDenied
from .models import MenuItem
from django import forms

# ModelForm interface wrapper for data validation
class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['name', 'description', 'price', 'category', 'is_available']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'is_available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

# Access validation helper mapping Roles to native Django Flags
def is_management(user):
    if user.is_authenticated and (user.is_staff or user.is_superuser):
        return True
    # Clean fallback: Return False instead of raising an unhandled exception block
    return False

# Public Content Pages
def home_view(request):
    return render(request, 'menu/home.html')

def about_view(request):
    return render(request, 'menu/about.html')

def contact_view(request):
    return render(request, 'menu/contact.html')

# READ: Pulls live table datasets from SQLite/PostgreSQL
def menu_view(request):
    items = MenuItem.objects.all().order_by('category')
    return render(request, 'menu/menu.html', {'items': items})

# CREATE: Staff / Admin Restricted
@login_required(login_url='/login/')
@user_passes_test(is_management, login_url='/login/')
def add_menu_item_view(request):
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu:menu')
    else:
        form = MenuItemForm()
    return render(request, 'menu/menu_form.html', {'form': form, 'title': 'Add New Item'})

# UPDATE: Staff / Admin Restricted
@login_required(login_url='/login/')
@user_passes_test(is_management, login_url='/login/')
def edit_menu_item_view(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu:menu')
    else:
        form = MenuItemForm(instance=item)
    return render(request, 'menu/menu_form.html', {'form': form, 'title': f'Edit {item.name}'})

# DELETE: Staff / Admin Restricted
@login_required(login_url='/login/')
@user_passes_test(is_management, login_url='/login/')
def delete_menu_item_view(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('menu:menu')
    # Context updated to 'object' to match your menu_confirm_delete.html requirements
    return render(request, 'menu/menu_confirm_delete.html', {'object': item})
