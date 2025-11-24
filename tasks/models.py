from django.db import models

# Create your models here.
class Task(models.Model):
    class TaskType(models.TextChoices):
        WORK = 'WORK','work'
        PERSONAL = 'PERS','Personal'
        STUDY = 'STUD','Study'
        OTHER = 'OTHR','Other'
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True,null=True)

    task_type = models.CharField(
        max_length=4,
        choices=TaskType.choices,
        default=TaskType.OTHER,
    )

    due_date = models.DateField(blank=True,null=True)

    is_done = models.BooleanField(default=False)

    create_at = models.DateTimeField(auto_now_add=True)
    update_ad = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.title} ({self.get_task_type_display()})'
