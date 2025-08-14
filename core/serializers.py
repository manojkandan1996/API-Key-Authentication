from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework_api_key.models import APIKey


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'is_staff']


class APIKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = APIKey
        fields = ['name', 'prefix', 'created', 'revoked']
