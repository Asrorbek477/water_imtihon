from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Suv, Mijoz, Admin, Haydovchi, Buyurtma
from .serializers import SuvSerializer, MijozSerializer, AdminSerializer, HaydovchiSerializer, BuyurtmaSerializer
from drf_yasg.utils import swagger_auto_schema

# --- SUV VIEW (APIView) ---
class SuvListCreateView(APIView):
    @swagger_auto_schema(responses={200: SuvSerializer(many=True)})
    def get(self, request):
        suvlar = Suv.objects.all()
        serializer = SuvSerializer(suvlar, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=SuvSerializer)
    def post(self, request):
        serializer = SuvSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SuvDetailView(APIView):
    def get_object(self, pk):
        try:
            return Suv.objects.get(pk=pk)
        except Suv.DoesNotExist:
            return None

    @swagger_auto_schema(responses={200: SuvSerializer()})
    def get(self, request, pk):
        suv = self.get_object(pk)
        if not suv: return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(SuvSerializer(suv).data)

    @swagger_auto_schema(request_body=SuvSerializer)
    def put(self, request, pk):
        suv = self.get_object(pk)
        serializer = SuvSerializer(suv, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(request_body=SuvSerializer)
    def patch(self, request, pk):
        suv = self.get_object(pk)
        serializer = SuvSerializer(suv, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        suv = self.get_object(pk)
        if suv:
            suv.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)

# --- MIJOZ VIEW (APIView + Qidiruv) ---
class MijozListCreateView(APIView):
    @swagger_auto_schema(responses={200: MijozSerializer(many=True)})
    def get(self, request):
        # Ism va tel raqami bo'yicha qidirish imkoniyati
        search = request.query_params.get('search', None)
        mijozlar = Mijoz.objects.all()
        if search:
            mijozlar = mijozlar.filter(Q(ism__icontains=search) | Q(tel__icontains=search))
        serializer = MijozSerializer(mijozlar, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=MijozSerializer)
    def post(self, request):
        serializer = MijozSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MijozDetailView(APIView):
    def get_object(self, pk):
        try: return Mijoz.objects.get(pk=pk)
        except Mijoz.DoesNotExist: return None

    @swagger_auto_schema(responses={200: MijozSerializer()})
    def get(self, request, pk):
        mijoz = self.get_object(pk)
        if not mijoz: return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(MijozSerializer(mijoz).data)

    @swagger_auto_schema(request_body=MijozSerializer)
    def put(self, request, pk):
        mijoz = self.get_object(pk)
        serializer = MijozSerializer(mijoz, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(request_body=MijozSerializer)
    def patch(self, request, pk):
        mijoz = self.get_object(pk)
        serializer = MijozSerializer(mijoz, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        mijoz = self.get_object(pk)
        if mijoz:
            mijoz.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)

# --- BUYURTMA VIEW (Generics + Pagination + Filter + Ordering) ---
class BuyurtmaListCreateView(generics.ListCreateAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = BuyurtmaSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['suv', 'mijoz'] # Suv va mijoz bo'yicha filter
    ordering_fields = ['sana']          # Sanasi bo'yicha ordering

# --- ADMIN VIEW (Faqat list va retrieve) ---
class AdminListView(generics.ListAPIView):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer

class AdminDetailView(generics.RetrieveAPIView):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer

# --- HAYDOVCHI VIEW (Faqat list va retrieve) ---
class HaydovchiListView(generics.ListAPIView):
    queryset = Haydovchi.objects.all()
    serializer_class = HaydovchiSerializer

class HaydovchiDetailView(generics.RetrieveAPIView):
    queryset = Haydovchi.objects.all()
    serializer_class = HaydovchiSerializer