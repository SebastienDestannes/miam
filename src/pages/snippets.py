from django.db import models
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.images.models import Image
from wagtail.images import get_image_model_string

from wagtail.snippets.models import register_snippet
from wagtail.models import Orderable

from modelcluster.fields import ParentalKey
from modelcluster.models import ClusterableModel

from wagtail.snippets.models import register_snippet



@register_snippet
class PracticalInfo(models.Model):
    title = models.CharField(max_length=80, default="Infos pratiques")

    address = models.TextField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)

    hours_1 = models.TextField(
        blank=True,
        help_text="Ex: Cantine\ndu Mardi au Samedi\nDe 12h15 à 13h45"
    )
    hours_2 = models.TextField(
        blank=True,
        help_text="Ex: Café Associatif\ndu Mardi au Samedi\nDe 11h à 15h"
    )

    map_url = models.URLField(blank=True, help_text="Lien Google Maps (optionnel)")

    panels = [
        FieldPanel("title"),
        MultiFieldPanel(
            [
                FieldPanel("address"),
                FieldPanel("phone"),
                FieldPanel("email"),
                FieldPanel("hours_1"),
                FieldPanel("hours_2"),
                FieldPanel("map_url"),
            ],
            heading="Contenu",
        ),
    ]

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Infos pratiques"
        verbose_name_plural = "Infos pratiques"

@register_snippet
class Partner(models.Model):
    name = models.CharField("Nom", max_length=120)
    url = models.URLField("Lien (optionnel)", blank=True)

    logo = models.ForeignKey(
        Image,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        verbose_name="Logo (optionnel)",
        help_text="PNG/JPG/SVG (si SVG autorisé). Idéalement fond transparent."
    )

    order = models.PositiveIntegerField("Ordre d’affichage", default=0)

    is_active = models.BooleanField("Actif", default=True)

    panels = [
        FieldPanel("name"),
        FieldPanel("url"),
        FieldPanel("logo"),
        MultiFieldPanel(
            [
                FieldPanel("order"),
                FieldPanel("is_active"),
            ],
            heading="Affichage",
        ),
    ]

    class Meta:
        verbose_name = "Partenaire"
        verbose_name_plural = "Partenaires"
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

class CarouselItem(Orderable):
    carousel = ParentalKey(
        "pages.CarouselSnippet",
        on_delete=models.CASCADE,
        related_name="items",
    )

    image = models.ForeignKey(
        get_image_model_string(),
        on_delete=models.PROTECT,
        related_name="+",
    )

    panels = [
        FieldPanel("image"),
    ]


@register_snippet
class CarouselSnippet(ClusterableModel):
    title = models.CharField(max_length=120)
    interval_ms = models.PositiveIntegerField(default=2000)

    panels = [
        FieldPanel("title"),
        FieldPanel("interval_ms"),
        InlinePanel("items", label="Images"),
    ]

    def __str__(self):
        return self.title