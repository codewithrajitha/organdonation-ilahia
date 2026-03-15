from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class User_Table(models.Model):
    LOGIN=models.ForeignKey(User,models.CASCADE)
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    photo=models.FileField(max_length=100)


class Hospital_Table(models.Model):
    LOGIN=models.ForeignKey(User,models.CASCADE)
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    latitude=models.CharField(max_length=100)
    longitude=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

class Complaint_Table(models.Model):
    USER=models.ForeignKey(User_Table,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)
    date=models.DateField(max_length=100)

class Organ_Table(models.Model):
    HOSPITAL=models.ForeignKey(Hospital_Table  ,models.CASCADE)
    quantity=models.CharField(max_length=100)
    organ_type=models.CharField(max_length=100)
    organ_condition=models.CharField(max_length=100)
    blood_type=models.CharField(max_length=100)

class Organrequest_Table(models.Model):
    USER=models.ForeignKey(User_Table,on_delete=models.CASCADE)
    ORGAN=models.ForeignKey(Organ_Table,on_delete=models.CASCADE)
    medical_condition=models.CharField(max_length=100)
    date=models.DateField()
    blood_group=models.CharField(max_length=100)
    medical_report=models.FileField()
    status=models.CharField(max_length=100)
    need_date=models.DateField()

class Organdonationpost_Table(models.Model):
    HOSPITAL=models.ForeignKey(Hospital_Table,on_delete=models.CASCADE)
    USER=models.ForeignKey(User_Table,on_delete=models.CASCADE)
    organtype=models.CharField(max_length=100)
    bloodgroup=models.CharField(max_length=100)
    age=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

