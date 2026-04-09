from django.urls import path
from .views import create_invoice

urlpatterns = [
    path('create/<int:order_id>/', create_invoice, name='create_invoice'),
]
