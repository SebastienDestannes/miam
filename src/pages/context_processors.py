from .snippets import PracticalInfo, Partner

def site_globals(request):
    return {
        "practical_info": PracticalInfo.objects.first(),
        "partners": Partner.objects.filter(is_active=True).order_by("order", "name"),
    }
