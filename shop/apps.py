from django.apps import AppConfig

class ShopConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'shop'

    def ready(self):
        from .models import Category, Tag
        if not Category.objects.exists():
            Category.objects.create(name="Телефоны")
            Category.objects.create(name="Одежда")
            Category.objects.create(name="Электроника")

        if not Tag.objects.exists():
            Tag.objects.create(name="Популярное")
            Tag.objects.create(name="Скидка")
            Tag.objects.create(name="Новинка")
