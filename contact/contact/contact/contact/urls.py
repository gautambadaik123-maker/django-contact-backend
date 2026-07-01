from django.urls import path
from . import views

urlpatterns = [
    # When a form is submitted to /api/contact/, return the success response
    path('api/contact/', views.success_response, name='contact-success'),
]
