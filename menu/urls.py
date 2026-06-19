from django.urls import path
from . import views

# This app_name matches the 'menu:' namespace prefix in your base.html navbar links!
app_name = 'menu'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('menu/', views.menu_view, name='menu'),
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
    
    # Management Action Routes
    path('menu/add/', views.add_menu_item_view, name='add_menu_item'),
    path('menu/edit/<int:pk>/', views.edit_menu_item_view, name='edit_menu_item'),
    path('menu/delete/<int:pk>/', views.delete_menu_item_view, name='delete_menu_item'),
]
