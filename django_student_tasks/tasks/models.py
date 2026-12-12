from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=150, verbose_name="عنوان وظیفه")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    due_date = models.DateField(null=True, blank=True, verbose_name="تاریخ انجام")
    is_completed = models.BooleanField(default=False, verbose_name="انجام شده")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["is_completed", "due_date", "-created_at"]
        verbose_name = "وظیفه"
        verbose_name_plural = "وظایف"

    def __str__(self):
        return self.title
