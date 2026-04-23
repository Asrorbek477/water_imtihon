from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from main.views import (
    SuvListCreateView, SuvDetailView,
    MijozListCreateView, MijozDetailView,
    BuyurtmaListCreateView,
    AdminListView, AdminDetailView,
    HaydovchiListView, HaydovchiDetailView
)

schema_view = get_schema_view(
    openapi.Info(
        title="Suv Yetkazib Berish API",
        default_version='v1',
        description="Imtihon loyihasi uchun API dokumentatsiyasi",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Swagger
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),

    # JWT Authentication
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Suv
    path('api/suvlar/', SuvListCreateView.as_view(), name='suv-list'),
    path('api/suvlar/<int:pk>/', SuvDetailView.as_view(), name='suv-detail'),

    # Mijoz
    path('api/mijozlar/', MijozListCreateView.as_view(), name='mijoz-list'),
    path('api/mijozlar/<int:pk>/', MijozDetailView.as_view(), name='mijoz-detail'),

    # Buyurtma (List va Post)
    path('api/buyurtmalar/', BuyurtmaListCreateView.as_view(), name='buyurtma-list'),

    # Admin (List va Retrieve)
    path('api/adminlar/', AdminListView.as_view(), name='admin-list'),
    path('api/adminlar/<int:pk>/', AdminDetailView.as_view(), name='admin-detail'),

    # Haydovchi (List va Retrieve)
    path('api/haydovchilar/', HaydovchiListView.as_view(), name='haydovchi-list'),
    path('api/haydovchilar/<int:pk>/', HaydovchiDetailView.as_view(), name='haydovchi-detail'),
]