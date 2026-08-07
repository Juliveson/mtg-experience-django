from django import forms

from .models import Inquiry

FIELD_CLASS = "field"


class InquiryForm(forms.ModelForm):
    # Honeypot: bots fill every field, humans never see this one.
    website = forms.CharField(required=False, widget=forms.HiddenInput())

    class Meta:
        model = Inquiry
        fields = ["name", "email", "company", "phone", "event_type", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={"placeholder": "Your full name", "autocomplete": "name"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "you@company.com", "autocomplete": "email"}
            ),
            "company": forms.TextInput(
                attrs={"placeholder": "Company or brand", "autocomplete": "organization"}
            ),
            "phone": forms.TextInput(
                attrs={"placeholder": "+254 700 000 000", "autocomplete": "tel"}
            ),
            "message": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": (
                        "Tell us about the campaign, event or creator you have in mind."
                    ),
                }
            ),
        }
        labels = {"event_type": "What is this about?"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name == "website":
                continue
            field.widget.attrs.setdefault("class", FIELD_CLASS)
            if field.required:
                field.widget.attrs["aria-required"] = "true"

    def clean_website(self) -> str:
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Unable to submit this form.")
        return ""

    def clean_message(self) -> str:
        message = self.cleaned_data["message"].strip()
        if len(message) < 20:
            raise forms.ValidationError(
                "Please give us a little more detail so we can route your enquiry."
            )
        return message
