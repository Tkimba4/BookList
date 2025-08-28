from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(['GET'])
def home(request):
    print("Home view called")
    return Response({"message": "Welcome to the Book List API!"})