from django.contrib import admin

from .models import Inquiry


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "event_type", "company", "created_at", "handled")
    list_filter = ("event_type", "handled", "created_at")
    search_fields = ("name", "email", "company", "message")
    list_editable = ("handled",)
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"
