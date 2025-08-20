from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Task, Tag
from .forms import TaskForm, TagForm


def home(request: HttpRequest) -> HttpResponse:
    tasks = Task.objects.all().order_by('is_done', '-created_at')
    return render(request, 'tasks/home.html', {'tasks': tasks})


def tag_list(request: HttpRequest) -> HttpResponse:
    tags = Tag.objects.all()
    return render(request, 'tasks/tags.html', {'tags': tags})


def task_create(request: HttpRequest) -> HttpResponse:
    form = TaskForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'tasks/task_form.html', {'form': form})


def task_update(request: HttpRequest, pk: int) -> HttpResponse:
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'tasks/task_form.html', {'form': form})


def task_delete(request: HttpRequest, pk: int) -> HttpResponse:
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('home')


def task_toggle(request: HttpRequest, pk: int) -> HttpResponse:
    task = get_object_or_404(Task, pk=pk)
    task.is_done = not task.is_done
    task.save()
    return redirect('home')


def tag_create(request: HttpRequest) -> HttpResponse:
    form = TagForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('tag_list')
    return render(request, 'tasks/tag_form.html', {'form': form})


def tag_update(request: HttpRequest, pk: int) -> HttpResponse:
    tag = get_object_or_404(Tag, pk=pk)
    form = TagForm(request.POST or None, instance=tag)
    if form.is_valid():
        form.save()
        return redirect('tag_list')
    return render(request, 'tasks/tag_form.html', {'form': form})


def tag_delete(request: HttpRequest, pk: int) -> HttpResponse:
    tag = get_object_or_404(Tag, pk=pk)
    tag.delete()
    return redirect('tag_list')
