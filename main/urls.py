from django.urls import path
from .views import *

urlpatterns = [
    path('suv/', SuvAPIView.as_view()),
    path('suv/<int:pk>/', SuvDetailAPIView.as_view()),

    path('mijoz/', MijozListAPIView.as_view()),

    path('buyurtma/', BuyurtmaListCreate.as_view()),

    path('admin/', AdminList.as_view()),
    path('admin/<int:pk>/', AdminDetail.as_view()),

    path('haydovchi/', HaydovchiList.as_view()),
    path('haydovchi/<int:pk>/', HaydovchiDetail.as_view()),
]