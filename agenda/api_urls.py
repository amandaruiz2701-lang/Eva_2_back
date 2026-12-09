from django.urls import path
from . import api_views

urlpatterns = [
    path('citas/', api_views.cita_list),
    path('citas/<int:pk>/', api_views.cita_detail),
]