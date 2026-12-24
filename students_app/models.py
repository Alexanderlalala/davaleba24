from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField(
        validators=[MinValueValidator(16), MaxValueValidator(60)]
    )
    course = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"