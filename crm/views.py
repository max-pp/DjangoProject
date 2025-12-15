from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Client, Deal, Note
from .forms import ClientForm, DealForm, NoteForm


ALLOWED_DEAL_STATUSES = {choice[0] for choice in Deal.Status.choices}


# CLIENTS

class ClientListView(ListView):
    model = Client
    template_name = "crm/client_list.html"
    context_object_name = "clients"
    paginate_by = 10
    ordering = ["-created_at"]

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get("q", "").strip()

        if q:
            qs = qs.filter(
                Q(name__icontains=q) |
                Q(phone__icontains=q) |
                Q(email__icontains=q)
            )

        return qs


class ClientDetailView(DetailView):
    model = Client
    template_name = "crm/client_detail.html"
    context_object_name = "client"

    def get_queryset(self):
        return super().get_queryset().prefetch_related("deals")


class ClientCreateView(CreateView):
    model = Client
    form_class = ClientForm
    template_name = "crm/form.html"
    success_url = reverse_lazy("crm:client_list")


class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientForm
    template_name = "crm/form.html"

    def get_success_url(self):
        return reverse_lazy("crm:client_detail", kwargs={"pk": self.object.pk})


class ClientDeleteView(DeleteView):
    model = Client
    template_name = "crm/confirm_delete.html"
    success_url = reverse_lazy("crm:client_list")


# DEALS

class DealListView(ListView):
    model = Deal
    template_name = "crm/deal_list.html"
    context_object_name = "deals"
    paginate_by = 10
    ordering = ["-created_at"]

    def get_queryset(self):
        qs = super().get_queryset().select_related("client")
        status = self.request.GET.get("status", "").strip()

        if status:
            if status in ALLOWED_DEAL_STATUSES:
                qs = qs.filter(status=status)
            else:
                qs = qs.none()

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["status"] = self.request.GET.get("status", "").strip()
        ctx["status_choices"] = Deal.Status.choices
        return ctx


class DealDetailView(DetailView):
    model = Deal
    template_name = "crm/deal_detail.html"
    context_object_name = "deal"

    def get_queryset(self):
        return super().get_queryset().select_related("client").prefetch_related("notes")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["notes"] = self.object.notes.order_by("-created_at")
        ctx["note_form"] = NoteForm()
        return ctx


class DealCreateView(CreateView):
    model = Deal
    form_class = DealForm
    template_name = "crm/form.html"

    def get_initial(self):
        initial = super().get_initial()
        client_id = self.request.GET.get("client")
        if client_id:
            initial["client"] = client_id
        return initial

    def get_success_url(self):
        return reverse_lazy("crm:deal_detail", kwargs={"pk": self.object.pk})


class DealUpdateView(UpdateView):
    model = Deal
    form_class = DealForm
    template_name = "crm/form.html"

    def get_success_url(self):
        return reverse_lazy("crm:deal_detail", kwargs={"pk": self.object.pk})


class DealDeleteView(DeleteView):
    model = Deal
    template_name = "crm/confirm_delete.html"
    success_url = reverse_lazy("crm:deal_list")


# NOTES

class NoteCreateOnDealView(View):
    def post(self, request, pk):
        deal = get_object_or_404(Deal, pk=pk)
        form = NoteForm(request.POST)

        if form.is_valid():
            note = form.save(commit=False)
            note.deal = deal
            note.save()

        return redirect("crm:deal_detail", pk=deal.pk)


class NoteUpdateView(UpdateView):
    model = Note
    form_class = NoteForm
    template_name = "crm/form.html"

    def get_success_url(self):
        return reverse_lazy("crm:deal_detail", kwargs={"pk": self.object.deal_id})


class NoteDeleteView(DeleteView):
    model = Note
    template_name = "crm/confirm_delete.html"

    def get_success_url(self):
        return reverse_lazy("crm:deal_detail", kwargs={"pk": self.object.deal_id})


# API

def api_clients(request):
    data = list(
        Client.objects.order_by("-created_at").values(
            "id", "name", "phone", "email", "created_at"
        )
    )
    return JsonResponse(data, safe=False)


def api_deals(request):
    status = request.GET.get("status", "").strip()
    qs = Deal.objects.select_related("client").order_by("-created_at")

    if status:
        if status not in ALLOWED_DEAL_STATUSES:
            return JsonResponse(
                {"error": "Invalid status", "allowed": sorted(ALLOWED_DEAL_STATUSES)},
                status=400
            )
        qs = qs.filter(status=status)

    data = list(
        qs.values(
            "id", "title", "amount", "status", "created_at",
            "client_id", "client__name"
        )
    )
    return JsonResponse(data, safe=False)
