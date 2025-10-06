from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router for API
router = DefaultRouter()
router.register(r'states', views.StateViewSet)
router.register(r'districts', views.DistrictViewSet)
router.register(r'blocks', views.BlockViewSet)
router.register(r'gram-panchayats', views.GramPanchayatViewSet)
router.register(r'villages', views.VillageViewSet)

urlpatterns = [
    path('', views.home, name='home'),       # homepage
    path('api/', include(router.urls)),      # API endpoints
]
