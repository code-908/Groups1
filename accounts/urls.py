from django.urls import path
from .views import RegisterCreateView

urlpatterns = [
    path('create/', RegisterCreateView.as_view())
]