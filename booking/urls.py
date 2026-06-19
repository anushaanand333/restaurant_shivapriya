from django.urls import path
from . import views

app_name = 'booking'

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),                             # User Registration
    path('book/', views.book_table_view, name='book_table'),                       # CREATE
    path('dashboard/', views.customer_dashboard_view, name='dashboard'),           # READ + Reports
    path('update/<int:pk>/', views.update_booking_view, name='update_booking'),    # UPDATE
    path('delete/<int:pk>/', views.delete_booking_view, name='delete_booking'),    # DELETE
]
