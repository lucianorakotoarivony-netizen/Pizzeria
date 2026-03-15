from django.db import models

class Category(models.Model):
    name = models.CharField("Nom", max_length = 200)
    order = models.PositiveIntegerField(default=0)
    is_active=models.BooleanField(default = True)

    class Meta:
        ordering=['order']
        verbose_name="Catégorie"
        verbose_name_plural="Catégories"
    
    def __str__(self) -> str:
        return self.name