from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Task
from .forms import TaskForm

def task_list(request):
    tasks = Task.objects.all()
    return render(request, "tasks/task_list.html", {"tasks": tasks})

def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "وظیفه جدید با موفقیت اضافه شد.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "افزودن وظیفه"})

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تغییرات ذخیره شد.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "ویرایش وظیفه"})

def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.is_completed = not task.is_completed
        task.save()
    return redirect("task_list")

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        messages.success(request, "وظیفه حذف شد.")
    return redirect("task_list")
