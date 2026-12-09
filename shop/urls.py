from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r'products', views.ProductViewSet, basename='api-products')
router.register(r'goods', views.GoodItemViewSet, basename='api-goods')
router.register(r'services', views.ServiceItemViewSet, basename='api-services')

urlpatterns = [
    # HTML беттер
    path("", views.products_page, name="home"),
    path("products/", views.products_page, name="products"),
    path("our-goods/", views.our_goods_page, name="our_goods"),
    path("services/", views.services_page, name="services"),
    path("about/", views.about_page, name="about"),

    # DRF API жолдору
    path("api/", include(router.urls)),
    path("api/about/", views.AboutAPIView.as_view(), name="api-about"),
]