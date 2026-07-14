from django.conf import settings

from .models import Category


def store_globals(request):
    """Data every page needs: nav categories and store identity."""
    return {
        "nav_categories": Category.objects.all(),
        "store_name": settings.STORE_NAME,
        "store_tagline": settings.STORE_TAGLINE,
        "instagram_url": settings.STORE_INSTAGRAM_URL,
        "currency": settings.STORE_CURRENCY,
    }
