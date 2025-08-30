from django.shortcuts import render
from rest_framework import generics
from .models import Jobs

from .serializers import JobsSerializer

# Create your views here.

class ApiHome(generics.ListAPIView):
    queryset = Jobs.objects.all()
    serializer_class = JobsSerializer
