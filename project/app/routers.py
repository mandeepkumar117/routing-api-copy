from rest_framework import routers
from .views import StudentViewSet
from .views import CybromViewSet
from .views import EmployeeViewSet
from .views import CartViewSet
from .views import CochingViewSet
from django.urls import path,include

# router = routers.SimpleRouter()
router=routers.DefaultRouter()
router.register(r'users', StudentViewSet)
router.register(r'cybrom', CybromViewSet)
router.register(r'employee', EmployeeViewSet)
router.register(r'cart', CartViewSet)
router.register(r'coching', CochingViewSet)
urlpatterns = router.urls