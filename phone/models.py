from django.db import models






class Phone(models.Model):
    brand = models.CharField(max_length=55)
    models = models.CharField(max_length=55)



    def __str__(self):
        return self.models