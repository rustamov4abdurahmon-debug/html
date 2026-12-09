
from rest_framework import serializers

from .models import AboutInfo, GoodItem, Product, ServiceItem


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class GoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GoodItem
        fields = "__all__"


class ServiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceItem
        fields = "__all__"


class AboutInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutInfo
        fields = "__all__"
