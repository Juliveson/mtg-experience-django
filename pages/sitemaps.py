from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    protocol = "https"
    changefreq = "monthly"

    priorities = {
        "pages:home": 1.0,
        "pages:creators": 0.9,
        "pages:contact": 0.8,
        "pages:about": 0.7,
    }

    def items(self) -> list[str]:
        return list(self.priorities)

    def location(self, item: str) -> str:
        return reverse(item)

    def priority(self, item: str) -> float:
        return self.priorities[item]


SITEMAPS = {"static": StaticViewSitemap}
