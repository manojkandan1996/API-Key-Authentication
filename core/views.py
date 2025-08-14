from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework_api_key.models import APIKey
from rest_framework.permissions import IsAuthenticated
from .serializers import APIKeySerializer, UserSerializer
from .permissions import IsEditor


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_api_key(request):
    api_key, key = APIKey.objects.create_key(name=f"{request.user.username}-key")
    return Response({
        "api_key": key,
        "message": "Save this key securely, it will not be shown again."
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsEditor])
def editor_only(request):
    return Response({"message": "Hello Editor! You have access."})
