from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import *
from .serializers import *

class SuvAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        data = Suv.objects.all()
        return Response(SuvSerializer(data, many=True).data)

    def post(self, request):
        ser = SuvSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors)


class SuvDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        obj = Suv.objects.get(id=pk)
        return Response(SuvSerializer(obj).data)

    def put(self, request, pk):
        obj = Suv.objects.get(id=pk)
        ser = SuvSerializer(obj, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors)

    def delete(self, request, pk):
        Suv.objects.get(id=pk).delete()
        return Response({"msg": "deleted"})

class BuyurtmaListCreate(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Buyurtma.objects.all()
    serializer_class = BuyurtmaSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['suv', 'mijoz']
    ordering_fields = ['sana']


class MijozListAPIView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Mijoz.objects.all()
    serializer_class = MijozSerializer
    filter_backends = [SearchFilter]
    search_fields = ['ism', 'tel']

class AdminList(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer

class AdminDetail(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer

class HaydovchiList(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Haydovchi.objects.all()
    serializer_class = HaydovchiSerializer


class HaydovchiDetail(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Haydovchi.objects.all()
    serializer_class = HaydovchiSerializer
