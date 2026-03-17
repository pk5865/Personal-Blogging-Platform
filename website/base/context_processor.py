from base.models import Categories


def get_categories(request):
    d={
        'categories':Categories.objects.all().order_by('created_at'),

    }
    return d