from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import (TaskSerializer,
                          TaskValidateSerializer,
                          TaskDetailSerializer)
from .models import Task


@api_view(['GET', 'POST'])
def task_list_api_view(request):
    if request.method == "GET":
        tasks = Task.objects.all()
        data = TaskSerializer(tasks, many=True).data

        return Response(data=data,
                        status=status.HTTP_200_OK)
    
    elif request.method == "POST":
        serializer = TaskValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        title = serializer.validated_data.get('title')
        description = serializer.validated_data.get('description')
        completed = serializer.validated_data.get('completed')

        Task.objects.create(
            title=title,
            description=description,
            completed=completed
        )

        tasks = Task.objects.all()
        return Response(data=TaskSerializer(tasks, many=True).data,
                        status=status.HTTP_201_CREATED)
    

@api_view(['GET', 'PUT', 'DELETE'])
def task_detail_api_view(request, id):
    try:
        task = Task.objects.get(id=id)
    except Task.DoesNotExist:
        return Response(data={'error': 'Task Not Found!'},
                        status=status.HTTP_404_NOT_FOUND)
    
    if request.method == "GET":
        data = TaskDetailSerializer(task).data
        return Response(data=data,
                        status=status.HTTP_200_OK)
    
    elif request.method == "PUT":
        serializer = TaskValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        task.title = serializer.validated_data.get('title')
        task.description = serializer.validated_data.get('description')
        task.completed = serializer.validated_data.get('completed')
        task.save()
            
        return Response(data=TaskDetailSerializer(task).data,
                        status=status.HTTP_201_CREATED)
    
    elif request.method == "DELETE":
        task.delete()
        tasks = Task.objects.all()
        return Response(data=TaskSerializer(tasks, many=True).data,
                        status=status.HTTP_204_NO_CONTENT)

