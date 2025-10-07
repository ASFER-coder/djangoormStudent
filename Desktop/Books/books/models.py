from django.db import models


class Author(models.Model):
    ism = models.CharField(max_length=100)
    tugilgan_yil = models.IntegerField()

    def __str__(self):
        return self.ism


class Book(models.Model):
    nomi = models.CharField(max_length=150)
    yil = models.IntegerField()
    muallif = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="kitoblar")

    def __str__(self):
        return self.nomi
