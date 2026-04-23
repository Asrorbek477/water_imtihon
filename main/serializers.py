from rest_framework import serializers
from .models import Admin, Suv, Mijoz, Haydovchi, Buyurtma

class AdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Admin
        fields = ['id', 'username', 'yosh', 'ish_vaqti']

    def validate_yosh(self, value):
        if value is not None and value < 19:
            raise serializers.ValidationError("Yoshingiz mos kelmaydi")
        return value

class SuvSerializer(serializers.ModelSerializer):
    class Meta:
        model = Suv
        fields = '__all__'

    def validate_litr(self, value):
        if value > 19:
            raise serializers.ValidationError("Bunday katta litrlarda suv sotilmaydi")
        return value

class MijozSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mijoz
        fields = '__all__'

class HaydovchiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Haydovchi
        fields = '__all__'

class BuyurtmaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Buyurtma
        fields = '__all__'
        read_only_fields = ['umumiy_narx', 'sana']

    def validate(self, data):
        mijoz = data.get('mijoz')
        if mijoz and mijoz.qarz > 500000:
            raise serializers.ValidationError({"mijoz": "Qarzingiz juda ko’p, buyurtma qilolmaysiz!"})
        return data