from django.db import models

# Create your models here.

class Studentlist(models.Model):

    id = models.IntegerField(primary_key=True)
    surname = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    name =  models.CharField(max_length=100)
    teachPeriod = models.CharField(max_length=10)
    unitCode =  models.CharField(max_length=10)
    teamId = models.CharField(max_length=10)


