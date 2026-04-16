from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock

class CarouselBlock(blocks.StructBlock):
    interval_ms = blocks.IntegerBlock(required=False, default=2000, help_text="Durée entre 2 images (ms)")
    images = blocks.ListBlock(
        ImageChooserBlock(),
        min_num=1,
        help_text="Choisis 1+ images"
    )

    class Meta:
        icon = "image"
        label = "Carrousel d’images"
