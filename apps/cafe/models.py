from django.db import models

# Create your models here.
class Cafe(models.Model):
    title = models.CharField(max_length=255, verbose_name='Название кафе')
    address = models.CharField(max_length=255, verbose_name='Адрес кафе')
    description = models.TextField(verbose_name='Описание кафе')
    menu = models.CharField(max_length=255, verbose_name='Меню кафе')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Кафе'
        verbose_name_plural = 'Кафе'