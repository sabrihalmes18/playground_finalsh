from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView
from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse_lazy
from .models import Message
from .forms import MessageForm

class InboxView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'messaging/inbox.html'
    context_object_name = 'messages_list'

    def get_queryset(self):
        return Message.objects.filter(to_user=self.request.user)

class OutboxView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'messaging/outbox.html'
    context_object_name = 'messages_list'

    def get_queryset(self):
        return Message.objects.filter(from_user=self.request.user)

class MessageDetailView(LoginRequiredMixin, DetailView):
    model = Message
    template_name = 'messaging/detail.html'
    context_object_name = 'message'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if obj.to_user == self.request.user and not obj.read:
            obj.read = True
            obj.save(update_fields=['read'])
        return obj

class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'messaging/compose.html'
    success_url = reverse_lazy('inbox')

    def form_valid(self, form):
        form.instance.from_user = self.request.user
        messages.success(self.request, 'Mensaje enviado.')
        return super().form_valid(form)
