from rest_framework import generics
from .serializers import UserRegistrationSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

# Registration
class RegisterView(generics.CreateAPIView):
    serializer_class = UserRegistrationSerializer
