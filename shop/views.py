from django.shortcuts import render
from rest_framework import status, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import AboutInfo, GoodItem, Product, ServiceItem
from .serializers import (
    AboutInfoSerializer,
    GoodItemSerializer,
    ProductSerializer,
    ServiceItemSerializer,
)


# --- DRF ViewSets (CRUD API) ---
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class GoodItemViewSet(viewsets.ModelViewSet):
    queryset = GoodItem.objects.all()
    serializer_class = GoodItemSerializer


class ServiceItemViewSet(viewsets.ModelViewSet):
    queryset = ServiceItem.objects.all()
    serializer_class = ServiceItemSerializer


# --- DRF APIView ("О нас" маалыматын алуу) ---
class AboutAPIView(APIView):
    def get(self, request):
        about = AboutInfo.objects.first()
        if not about:
            return Response({}, status=status.HTTP_200_OK)
        serializer = AboutInfoSerializer(about, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)


# --- HTML барактарды ачуучу views ---
def products_page(request):
    return render(request, "shop/products.html")


def our_goods_page(request):
    return render(request, "shop/our_goods.html")


def services_page(request):
    return render(request, "shop/services.html")


def about_page(request):
    return render(request, "shop/about.html")