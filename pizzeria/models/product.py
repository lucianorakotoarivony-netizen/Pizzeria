from django.db import models
from .category import Category
from filer.fields.image import FilerImageField
class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete = models.CASCADE,
        related_name="produit")
    name = models.CharField(max_length = 100, unique = True)
    description = models.TextField(blank = True)
    ingredients = models.TextField("Liste des ingredients")
    image = FilerImageField(null = True,
                            blank = True,
                            on_delete = models.SET_NULL,
                            related_name="+")
    price= models.PositiveIntegerField("Prix", blank=True, null=True, help_text="Ex : 10000")
    order= models.PositiveIntegerField(default = True)
    size= models.PositiveIntegerField("Taille", help_text="Pas d'unité", blank = True, null=True)
    sauce = models.CharField(max_length=50, blank=True, null=True)
    other = models.TextField(blank= True, null = True, help_text="Informations spécifiques non prévues (ex: type de pain, anecdote de préparation...)")
    is_active = models.BooleanField(default = True)

    class Meta:
        ordering = ["order"]
    def __str__(self) -> str:
        return self.name

