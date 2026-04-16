# src/pages/models.py
from django.db import models
from django.utils import timezone

from wagtail.models import Page
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from wagtail.search import index
from wagtail import blocks
from .blocks import CarouselBlock

from wagtail.documents.models import Document

# -------------------------
# Pages génériques
# -------------------------

class HomePage(Page):
    template = "pages/home_page.html"

    intro = RichTextField(blank=True, features=["bold", "italic", "link", "ol", "ul"])

    carousel = models.ForeignKey(
        "pages.CarouselSnippet",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
        FieldPanel("carousel"),
    ]

class StandardPage(Page):
    template = "pages/standard_page.html"
    intro = RichTextField(blank=True, features=["bold", "italic", "link", "ol", "ul"])
    body = RichTextField(blank=True)
    header_image = models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )

    content_panels = Page.content_panels + [
        FieldPanel('header_image'),
        FieldPanel("intro"),
        FieldPanel("body"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField("intro"),
        index.SearchField("body"),
    ]


# -------------------------
# Menus
# -------------------------

class MenuIndexPage(Page):
    template = "pages/menu_index_page.html"
    intro = RichTextField(blank=True)

    # Wagtail: "subpage_types" limite ce qu'on peut créer en dessous
    subpage_types = ["pages.MenuPage"]

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
    ]

    def get_context(self, request):
        context = super().get_context(request)
        # Menus enfants, triés par date de début décroissante
        context["menus"] = (
            MenuPage.objects.child_of(self)
            .live()
            .order_by("-start_date", "-first_published_at")
        )
        return context


class MenuPage(Page):
    template = "pages/menu_page.html"
    start_date = models.DateField("Début de période", default=timezone.now)
    end_date = models.DateField("Fin de période", blank=True, null=True)
    body = RichTextField("Contenu du menu", blank=True)
    summary = models.CharField(
        "Description courte",
        max_length=250,
        blank=True,
        help_text="Optionnel – une phrase d’introduction"
    )

    pdf = models.ForeignKey(
        Document,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        verbose_name="Menu en PDF (recommandé)",
    )

    parent_page_types = ["pages.MenuIndexPage"]
    subpage_types = []

    content_panels = Page.content_panels + [
        FieldPanel("start_date"),
        FieldPanel("end_date"),
        FieldPanel("summary"),
        FieldPanel("body"),
        FieldPanel("pdf"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField("summary"),
        index.SearchField("body"),
    ]


# -------------------------
# Agenda
# -------------------------

class AgendaIndexPage(Page):
    template = "pages/agenda_index_page.html"
    intro = RichTextField(blank=True)

    subpage_types = ["pages.EventPage"]

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
    ]

    def get_context(self, request):
        context = super().get_context(request)
        today = timezone.localdate()

        qs = EventPage.objects.child_of(self).live()

        context["upcoming_events"] = qs.filter(date__gte=today).order_by("date", "time")
        context["past_events"] = qs.filter(date__lt=today).order_by("-date", "-time")
        return context


class EventPage(Page):
    template = "pages/event_page.html"
    date = models.DateField("Date")
    time = models.TimeField("Heure (optionnelle)", blank=True, null=True)
    location = models.CharField("Lieu", max_length=250, blank=True)
    body = RichTextField("Description", blank=True)

    parent_page_types = ["pages.AgendaIndexPage"]
    subpage_types = []

    content_panels = Page.content_panels + [
        FieldPanel("date"),
        FieldPanel("time"),
        FieldPanel("location"),
        FieldPanel("body"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField("location"),
        index.SearchField("body"),
    ]


# -------------------------
# Actualités (optionnel)
# -------------------------

class BlogIndexPage(Page):
    template = "pages/blog_index_page.html"
    intro = RichTextField(blank=True)

    subpage_types = ["pages.BlogPage"]

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
    ]

    def get_context(self, request):
        context = super().get_context(request)
        context["posts"] = (
            BlogPage.objects.child_of(self)
            .live()
            .order_by("-date", "-first_published_at")
        )
        return context


class BlogPage(Page):
    template = "pages/blog_page.html"
    date = models.DateField("Date", default=timezone.localdate)
    intro = models.CharField("Chapeau", max_length=250, blank=True)
    body = RichTextField(blank=True)

    parent_page_types = ["pages.BlogIndexPage"]
    subpage_types = []

    content_panels = Page.content_panels + [
        FieldPanel("date"),
        FieldPanel("intro"),
        FieldPanel("body"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField("intro"),
        index.SearchField("body"),
    ]

class DonationPage(Page):
    template = "pages/donation_page.html"
    parent_page_types = ["pages.HomePage"]
    subpage_types = []

    helloasso_url = models.URLField(
        "URL HelloAsso (widget)",
        blank=True,
        null=True,
        help_text="Ex: https://www.helloasso.com/associations/miam-collectif/formulaires/4/widget"
    )

    content_panels = Page.content_panels + [
        FieldPanel("helloasso_url"),
    ]