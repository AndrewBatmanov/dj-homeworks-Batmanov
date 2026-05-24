from django.db import models

class Phone(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.URLField(max_length=500, blank=True)
    release_date = models.DateField(null=True, blank=True)
    lte_exists = models.BooleanField(default=False)
    slug = models.SlugField(max_length=250, unique=True)

    def __str__(self):
        return self.name