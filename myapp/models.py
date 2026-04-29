from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    marks = models.IntegerField()

    def _str_(self):
        return self.name
