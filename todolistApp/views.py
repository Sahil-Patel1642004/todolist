from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from .models import Task
from .form import TaskForm, RegisterForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
from django.contrib import messages

def register_view(request):
    form = RegisterForm()
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    return render(request, 'register.html', {'form': form})

@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user)
    form = TaskForm()
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('home')
    return render(request, 'home.html', {'tasks': tasks, 'form': form})

@login_required
def update_task(request, pk):
    try:
        task = get_object_or_404(Task, id=pk, user=request.user)
        form = TaskForm(instance=task)
        if request.method == 'POST':
            form = TaskForm(request.POST, instance=task)
            if form.is_valid():
                form.save()
                messages.success(request, 'Task updated successfully!')
                return redirect('home')
        return render(request, 'update_task.html', {'form': form})
    except Http404:
        messages.error(request, 'Task not found or you do not have permission to edit it.')
        return redirect('home')

@login_required
def delete_task(request, pk):
    try:
        task = get_object_or_404(Task, id=pk, user=request.user)
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('home')
    except Http404:
        messages.error(request, 'Task not found or you do not have permission to delete it.')
        return redirect('home')

def custom_logout_view(request):
    if request.user.is_authenticated:
        # Check if the User model has last_logout field before using it
        try:
            if hasattr(request.user, 'last_logout'):
                request.user.last_logout = now()
                request.user.save()
        except Exception as e:
            # Log the error but don't break the logout process
            print(f"Error saving last_logout: {e}")

    # Log out the user
    logout(request)

    # Optionally: show custom message page
    return render(request, 'logout.html') 
