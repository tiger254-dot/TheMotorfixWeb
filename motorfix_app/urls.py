from django.urls import path, include
from . import views

urlpatterns = [
    path('home/', views.home),
    path('', views.home, name='home'),  # root URL

    path('services/', views.services, name='services'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    path('book-service/', views.book_service, name='book_service'),
    path('book-service/<int:mechanic_id>/', views.book_service, name='book_service_with_mechanic'),

    path('booking-success/', views.booking_success, name='booking_success'),
    path('booking-success/<int:booking_id>/', views.booking_success, name='booking_success_detail'),

    path('view-users/', views.view_users, name='view_users'),
    path('manage-bookings/', views.manage_bookings, name='manage_bookings'),

    # Keeps Django’s language system available
    path('i18n/', include('django.conf.urls.i18n')),
]
