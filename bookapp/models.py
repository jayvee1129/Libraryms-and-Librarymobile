from django.db import models

# Create your models here.
class bookapp(models.Model):
    Title = models.CharField(max_length=200)
    Author = models.CharField(max_length=200)
    Isbn = models.CharField(max_length=13, unique=True)
    Published_date = models.DateField()
    Genre = models.CharField(max_length=200)
    Date_added = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.title 