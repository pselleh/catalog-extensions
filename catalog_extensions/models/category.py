from django.core.exceptions import ValidationError
from django.db import models


class CatalogCategory(models.Model):
    key = models.SlugField(
        max_length=100,
        unique=True,
    )
    name = models.CharField(
        max_length=200,
    )
    parent = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.PROTECT,
        related_name="children",
    )
    description = models.TextField(
        blank=True,
    )
    display_order = models.PositiveIntegerField(
        default=0,
    )
    is_active = models.BooleanField(
        default=True,
    )
    created = models.DateTimeField(
        auto_now_add=True,
    )
    modified = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = (
            "display_order",
            "name",
        )
        verbose_name_plural = "catalog categories"

    def clean(self):
        super().clean()
        if self.parent_id:
            if self.pk and self.parent_id == self.pk:
                raise ValidationError({"parent": "A category cannot be its own parent."})
            if self.parent.parent_id is not None:
                raise ValidationError({"parent": "Only two taxonomy levels are supported."})
            if self.pk and self.children.exists():
                raise ValidationError({"parent": "A category with children cannot become a child."})

    def __str__(self):
        return self.name
