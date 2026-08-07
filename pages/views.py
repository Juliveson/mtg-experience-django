from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_safe

from . import site_data
from .forms import InquiryForm

META = {
    "home": {
        "title": "MTG Experience | Talent Management for Creators in Kenya",
        "description": (
            "MTG Experience is a Nairobi based talent management company that discovers, develops "
            "and represents creators, comedians and entertainers for brands and events."
        ),
    },
    "about": {
        "title": "About MTG Experience | Creator Talent Management in Nairobi",
        "description": (
            "How a company built around Mokaya The Goat became a professional talent management "
            "brand representing comedians, presenters, photographers and digital creators."
        ),
    },
    "creators": {
        "title": "Our Creators | The MTG Experience Roster",
        "description": (
            "Meet the MTG Experience roster: comedians, presenters, photographers and digital "
            "creators represented across comedy, lifestyle, entertainment and digital media."
        ),
    },
    "contact": {
        "title": "Contact MTG Experience | Book Talent or Join the Roster",
        "description": (
            "Talk to MTG Experience about booking talent, brand campaigns, event hosting or "
            "joining the roster. Based in Nairobi, working across Kenya and East Africa."
        ),
    },
    "thank_you": {
        "title": "Inquiry Received | MTG Experience",
        "description": (
            "Thank you for contacting MTG Experience. Our team will be in touch shortly."
        ),
    },
}


def _base_context(page: str, **extra: object) -> dict[str, object]:
    return {"meta": META[page], "page": page, "images": site_data.IMAGES, **extra}


@require_safe
def home(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "pages/home.html",
        _base_context(
            "home",
            stats=site_data.STATS,
            services=site_data.SERVICES,
            values=site_data.VALUES,
            featured_creators=site_data.CREATORS[:3],
        ),
    )


@require_safe
def about(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "pages/about.html",
        _base_context("about", milestones=site_data.MILESTONES, values=site_data.VALUES),
    )


@require_safe
def creators(request: HttpRequest) -> HttpResponse:
    return render(
        request, "pages/creators.html", _base_context("creators", creators=site_data.CREATORS)
    )


def contact(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = InquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your enquiry is in. We will be in touch shortly.")
            # Post/Redirect/Get so a refresh cannot resubmit the enquiry.
            return redirect(reverse("pages:thank_you"))
    else:
        form = InquiryForm()

    return render(request, "pages/contact.html", _base_context("contact", form=form))


@require_safe
def thank_you(request: HttpRequest) -> HttpResponse:
    return render(request, "pages/thank_you.html", _base_context("thank_you"))


@require_safe
def robots_txt(request: HttpRequest) -> HttpResponse:
    sitemap_url = request.build_absolute_uri(reverse("django.contrib.sitemaps.views.sitemap"))
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "",
        f"Sitemap: {sitemap_url}",
        "",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")
