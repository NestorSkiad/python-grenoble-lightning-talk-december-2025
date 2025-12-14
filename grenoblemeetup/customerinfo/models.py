from django.db import models


# Create your models here.

class UserInfo(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    email = models.EmailField()
    birth_date = models.DateField()
    children = models.PositiveIntegerField(default=0)
    ssn = models.CharField(max_length=9)
    father_ugly = models.BooleanField(default=True)
    mother_ugly = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} {self.email} {self.birth_date} {str(self.children)} {self.ssn} {self.father_ugly} {self.mother_ugly}"
