from django import forms
from .models import Task, Tag


class TaskForm(forms.ModelForm):
    class Meta:
        model: type[Task] = Task
        fields: list[str] = ['content', 'deadline', 'tags', 'is_done']


class TagForm(forms.ModelForm):
    class Meta:
        model: type[Tag] = Tag
        fields: list[str] = ['name']
