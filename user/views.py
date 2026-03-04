from django.shortcuts import render
from .serializers import UserSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view

from services.onboarding_service import create_user_and_wallet

# Create your views here.

@api_view(['POST'])
def create_user(request):
    serializer = UserSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user, wallet = create_user_and_wallet(serializer.validated_data)
    #serializer.save()
    return Response({"message": "Successfully registered!"}, status=status.HTTP_201_CREATED)
