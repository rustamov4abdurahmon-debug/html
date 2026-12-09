from django.contrib import admin

from .models import AboutInfo, GoodItem, Product, ServiceItem


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "price")
    search_fields = ("title", "description")
    list_filter = ("price",)
    fields = ("title", "description", "price", "image")


@admin.register(GoodItem)
class GoodItemAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "price")
    list_filter = ("category",)
    search_fields = ("title", "category")
    fields = ("title", "category", "price", "image")


@admin.register(ServiceItem)
class ServiceItemAdmin(admin.ModelAdmin):
    list_display = ("title", "price")
    search_fields = ("title", "description", "price")
    fields = ("title", "description", "price", "image")


@admin.register(AboutInfo)
class AboutInfoAdmin(admin.ModelAdmin):
    list_display = ("company_name", "phone", "address")
    search_fields = ("company_name", "subtitle", "phone", "address")
    fields = (
        "company_name",
        "subtitle",
        "about_text",
        "phone",
        "address",
        "banner_image",
    )