from django import forms
from django.contrib.auth.models import User
from .models import Message

class MessageForm(forms.ModelForm):
    to_user = forms.ModelChoiceField(queryset=User.objects.all(), label='Para')

    class Meta:
        model = Message
        fields = ['to_user', 'subject', 'body']
