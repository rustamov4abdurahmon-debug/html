from django.db import models


class Product(models.Model):
    title = models.CharField("Аталышы", max_length=200)
    description = models.TextField("Сүрөттөмөсү", blank=True)
    price = models.DecimalField("Баасы (сом)", max_digits=10, decimal_places=2)
    image = models.ImageField("Сүрөтү", upload_to="products/", blank=True, null=True)

    class Meta:
        verbose_name = "Продукция"
        verbose_name_plural = "Продукция"

    def __str__(self):
        return self.title


class GoodItem(models.Model):
    title = models.CharField("Товардын аталышы", max_length=200)
    category = models.CharField("Категориясы", max_length=100, blank=True)
    price = models.DecimalField("Баасы (сом)", max_digits=10, decimal_places=2)
    image = models.ImageField("Сүрөтү", upload_to="goods/", blank=True, null=True)

    class Meta:
        verbose_name = "Товар (Наши товары)"
        verbose_name_plural = "Наши товары"

    def __str__(self):
        return self.title


class ServiceItem(models.Model):
    title = models.CharField("Кызматтын аталышы", max_length=200)
    description = models.TextField("Кызмат жөнүндө")
    price = models.CharField("Баасы / Шарты", max_length=100, blank=True)
    image = models.ImageField("Сүрөтү", upload_to="services/", blank=True, null=True)

    class Meta:
        verbose_name = "Кызмат (Услуга)"
        verbose_name_plural = "Услуги"

    def __str__(self):
        return self.title


class AboutInfo(models.Model):
    company_name = models.CharField("Компаниянын аты", max_length=200)
    subtitle = models.CharField("Кыскача ураан", max_length=255, blank=True)
    about_text = models.TextField("Биз жөнүндө маалымат")
    phone = models.CharField("Телефон", max_length=50, blank=True)
    address = models.CharField("Дареги", max_length=255, blank=True)
    banner_image = models.ImageField("Сүрөтү", upload_to="about/", blank=True, null=True)

    class Meta:
        verbose_name = "Биз жөнүндө (О нас)"
        verbose_name_plural = "О нас"

    def __str__(self):
        return self.company_name