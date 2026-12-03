from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Channel, Message, Server


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username",)


class ServerForm(forms.ModelForm):
    class Meta:
        model = Server
        fields = ("name",)


class ChannelForm(forms.ModelForm):
    class Meta:
        model = Channel
        fields = ("name", "kind")


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ("content",)


class JoinForm(forms.Form):
    code = forms.CharField(label="Код приглашения", max_length=16)
