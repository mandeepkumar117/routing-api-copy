# from app.models import Student
# from .serializers import Stu_serealizers
# from rest_framework import generics


# class Stu_List(generics.ListCreateAPIView):
#     queryset = Student.objects.all()
#     serializer_class = Stu_serealizers


# class Stu_Detail(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Student.objects.all()
#     serializer_class = Stu_serealizers


from rest_framework import viewsets
from .models import *
from .serializers import Stu_serealizers
from .serializers import Cybrom_serializers
from .serializers import Employee_Seializers
from .serializers import Cart_serializers
from .serializers import Coching_serializers
from rest_framework.permissions import IsAuthenticated,IsAuthenticatedOrReadOnly,AllowAny,IsAdminUser



class StudentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Student.objects.all()
    serializer_class = Stu_serealizers

class CybromViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Cybrom.objects.all()
    serializer_class = Cybrom_serializers

class EmployeeViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Employee.objects.all()
    serializer_class = Employee_Seializers

class CartViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAdminUser]
    queryset = Cart.objects.all()
    serializer_class =Cart_serializers

class CochingViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing accounts.
    """
    queryset = Coching.objects.all()
    serializer_class = Coching_serializers

