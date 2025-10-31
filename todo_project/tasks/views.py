# tasks/views.py
from django.shortcuts import render, redirect
from .models import Task

def task_list(request):
    
    if request.method == 'POST':
        title_from_form = request.POST.get('title')
        desc_from_form = request.POST.get('description')
        deadline_from_form = request.POST.get('deadline')

        Task.objects.create(
            title=title_from_form,
            description=desc_from_form,
            deadline=deadline_from_form
        )
        return redirect('task_list') 
        
    tasks_from_db = Task.objects.filter(completed=False).order_by('deadline', '-created_at')
    completed_tasks = Task.objects.filter(completed=True).order_by('-created_at')

    context = {
        'tasks': tasks_from_db,
        'completed_tasks': completed_tasks
    }
    return render(request, 'tasks/index.html', context)

def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect('task_list')

def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect('task_list')