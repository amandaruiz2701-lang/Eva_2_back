from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Cita
from .serializers import CitaSerializer

@api_view(['GET', 'POST'])
def cita_list(request):
    if request.method == 'GET':
        citas = Cita.objects.all()
        serializer = CitaSerializer(citas, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = CitaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def cita_detail(request, pk):
    try:
        cita = Cita.objects.get(pk=pk)
    except Cita.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CitaSerializer(cita)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = CitaSerializer(cita, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        cita.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)