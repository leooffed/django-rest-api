from django.urls import path
from .views import ApiHome

urlpatterns = [
    # Define your API view URLs here
    path("", ApiHome.as_view(), name="apis"),
]