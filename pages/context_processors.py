from django.conf import settings
from django.http import HttpRequest

from . import site_data


def site_context(request: HttpRequest) -> dict[str, object]:
    """Brand, navigation and absolute-URL data every template needs."""
    return {
        "brand": site_data.BRAND,
        "nav_links": site_data.NAV_LINKS,
        "socials": site_data.SOCIALS,
        "facebook_app_id": settings.FACEBOOK_APP_ID,
        "site_root": f"{settings.SITE_PROTOCOL}://{settings.SITE_DOMAIN}",
        "canonical_url": request.build_absolute_uri(request.path),
    }
