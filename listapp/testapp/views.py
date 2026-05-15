from django.shortcuts import render, redirect
from testapp.models import Task
from testapp.forms import TaskForm

# Create your views here.

def todo_list(request):
    tasks = Task.objects.all()
    active_count = Task.objects.filter(completed=False).count()
    completed_count = Task.objects.filter(completed=True).count()
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
    else:
        form = TaskForm()
    return render(request, 'testapp/todo.html', {'tasks': tasks, 'form': form, 'active_count': active_count,
        'completed_count': completed_count,})

def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect('todo_list')

def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect('todo_list')
