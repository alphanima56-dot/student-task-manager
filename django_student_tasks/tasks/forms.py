from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "due_date"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "مثلاً: آماده‌سازی پروژه جنگو"}),
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "توضیحات وظیفه..."}),
            "due_date": forms.DateInput(attrs={"type": "date"}),
        }
