from django.db import models

# Create your models here.
class ContactDb(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.EmailField(max_length=100)
    message = models.CharField(max_length=3000)

    def __str__(self):
        return self.Name