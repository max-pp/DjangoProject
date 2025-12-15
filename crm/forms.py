from django import forms
from .models import Client, Deal, Note


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ["name", "phone", "email"]


class DealForm(forms.ModelForm):
    class Meta:
        model = Deal
        fields = ["client", "title", "amount", "status"]


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["text"]
        widgets = {"text": forms.Textarea(attrs={"rows": 3})}
