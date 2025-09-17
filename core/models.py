from django.db import models

# Create your models here.
class AcademicYear(models.Model):
    name = models.CharField(max_length=100)
    # start_date = models.DateField()
    # end_date = models.DateField()

    def __str__(self):
        return self.name
    

class Subject(models.Model):
    name = models.CharField(max_length=100)
    # code = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    

class Student(models.Model):
    name = models.CharField(max_length=100)
    year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE)
    subjects = models.ManyToManyField(Subject)

    def __str__(self):
        return self.name
    
