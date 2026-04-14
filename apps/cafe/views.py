from django.shortcuts import render
from rest_framework import viewsets
from .models import Cafe
from .serializers import CafeSerializer
# Create your views here.

class CafeViewSet(viewsets.ModelViewSet):
    queryset = Cafe.objects.all()
    serializer_class = CafeSerializer