from django.db import models

class Yonalish(models.Model):
    nom=models.CharField(max_length=100)
    aktiv=models.BooleanField(default=True)
    def __str__(self):
        return self.nom

class Fan(models.Model):
    nom=models.CharField(max_length=100)
    asosi=models.BooleanField(default=True)
    yonalish=models.ForeignKey(Yonalish,on_delete=models.CASCADE)
    def __str__(self):
        return self.nom
class Ustoz(models.Model):
    ism=models.CharField(max_length=100)
    yosh=models.PositiveIntegerField()
    jins=models.CharField(max_length=100,choices=(('Erkak','Erkak'),('Ayol','Ayol')))
    daraja=models.CharField(max_length=100)
    fan=models.ManyToManyField(Fan)
    def __str__(self):
        return self.ism
from django.db import models

class Darslik(models.Model):
    nomi = models.CharField(max_length=200)
    muallif = models.CharField(max_length=100)

    def __str__(self):
        return self.nomi