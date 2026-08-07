from django.urls import path

from . import views

app_name = "pages"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("creators/", views.creators, name="creators"),
    path("contact/", views.contact, name="contact"),
    path("contact/thank-you/", views.thank_you, name="thank_you"),
]
