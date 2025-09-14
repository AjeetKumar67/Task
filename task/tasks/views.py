import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import TaskSerializer
import logging
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from . import db_utils

logger = logging.getLogger(__name__)

@api_view(['GET', 'POST'])
def task_list(request):
    if request.method == 'GET':
        try:
            tasks = db_utils.get_all_tasks()
            return Response(tasks)
        except Exception as e:
            logger.error(f"Error fetching tasks: {e}")
            return Response({'error': 'Failed to fetch tasks'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    elif request.method == 'POST':
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            try:
                task_id = db_utils.create_task(
                    serializer.validated_data['title'],
                    serializer.validated_data.get('description', ''),
                    serializer.validated_data.get('due_date'),
                    serializer.validated_data.get('status', 'pending')
                )
                serializer.validated_data['id'] = task_id
                return Response(serializer.validated_data, status=status.HTTP_201_CREATED)
            except Exception as e:
                logger.error(f"Error creating task: {e}")
                return Response({'error': 'Failed to create task'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def task_detail(request, pk):
    try:
        task = db_utils.get_task_by_id(pk)
        if not task:
            return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        logger.error(f"Error fetching task {pk}: {e}")
        return Response({'error': 'Failed to fetch task'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    if request.method == 'GET':
        return Response(task)

    elif request.method == 'PUT':
        serializer = TaskSerializer(task, data=request.data)
        if serializer.is_valid():
            try:
                db_utils.update_task(
                    pk,
                    serializer.validated_data['title'],
                    serializer.validated_data.get('description', ''),
                    serializer.validated_data.get('due_date'),
                    serializer.validated_data.get('status', 'pending')
                )
                return Response(serializer.validated_data)
            except Exception as e:
                logger.error(f"Error updating task {pk}: {e}")
                return Response({'error': 'Failed to update task'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        try:
            db_utils.delete_task(pk)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            logger.error(f"Error deleting task {pk}: {e}")
            return Response({'error': 'Failed to delete task'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

def task_list_view(request):
    try:
        tasks = db_utils.get_all_tasks()
        return render(request, 'tasks/task_list.html', {'tasks': tasks})
    except Exception as e:
        logger.error(f"Error fetching tasks for template: {e}")
        return render(request, 'tasks/task_list.html', {'tasks': [], 'error': 'Failed to load tasks'})

def task_form_view(request, pk=None):
    if pk:
        try:
            task = db_utils.get_task_by_id(pk)
            if not task:
                return render(request, 'tasks/task_form.html', {'error': 'Task not found'})
        except Exception as e:
            logger.error(f"Error fetching task {pk} for form: {e}")
            return render(request, 'tasks/task_form.html', {'error': 'Failed to load task'})
    else:
        task = None

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        due_date = request.POST.get('due_date')
        status_val = request.POST.get('status', 'pending')

        try:
            if pk:
                db_utils.update_task(pk, title, description, due_date, status_val)
            else:
                db_utils.create_task(title, description, due_date, status_val)
            return redirect('task_list_view')
        except Exception as e:
            logger.error(f"Error saving task: {e}")
            return render(request, 'tasks/task_form.html', {'task': task, 'error': 'Failed to save task'})

    return render(request, 'tasks/task_form.html', {'task': task})

def task_delete_view(request, pk):
    if request.method == 'POST':
        try:
            db_utils.delete_task(pk)
            return redirect('task_list_view')
        except Exception as e:
            logger.error(f"Error deleting task {pk}: {e}")
            return redirect('task_list_view')
    return redirect('task_list_view')
