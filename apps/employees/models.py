from django.db import models

# Create your models here.
class Employees(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Имя ")
    last_name = models.CharField(max_length=50, verbose_name="Фамилия ")
    position = models.CharField(max_length=100, verbose_name="местоположение ")
    salary = models.IntegerField()
    created_at = models.DateTimeField(verbose_name="дата и время создания")

    def __str__(self):
        return self.firstname