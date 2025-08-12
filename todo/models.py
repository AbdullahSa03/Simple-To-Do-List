from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)  # to-do task title/information
    completed = models.BooleanField(default=False)  # is task done or not done

    def __str__(self):
        return self.title
