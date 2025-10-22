from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    num1 = models.FloatField()
    num2 = models.FloatField()
    operator = models.CharField(max_length=1, choices=[('+', 'Addition'), ('-', 'Subtraction'), ('*', 'Multiplication'), ('/', 'Division')])
    result = models.FloatField()

    def __str__(self):
        return f"{self.num1} {self.operator} {self.num2} = {self.result}"