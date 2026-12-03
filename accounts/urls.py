"""Defines URL patterns for the accounts app."""
from django.urls import path, include
from . import views

app_name = 'accounts'
urlpatterns = [
    #include the built-in authentication URLs
    path('', include('django.contrib.auth.urls')),
    # Registration page.
    path('register/', views.register, name='register'),
 ]   
