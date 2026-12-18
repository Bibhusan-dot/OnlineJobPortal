from django.db import models

# Create your models here.
class jobApplicant(models.Model):
    name = models.CharField(max_length=200)
    experience = models.CharField(max_length=200)
    def __str__(self):
        return self.name