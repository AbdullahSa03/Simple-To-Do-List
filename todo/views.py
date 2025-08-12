from django.shortcuts import render, redirect
from .models import Task
from django.shortcuts import get_object_or_404

def index(request):
    tasks = Task.objects.all()  # get all the registered tasks

    if request.method == 'POST':
        title = request.POST.get('title')  # get new task title from textbox
        if title:
            Task.objects.create(title=title)  # add the task
        return redirect('index')  # refresh page to take effects
    
    return render(request, 'index.html', {'tasks': tasks})

def toggle_task(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(Task, pk=task_id) # in case of a not found object
        task.completed = not task.completed
        task.save()
    return redirect('index')
