from django.shortcuts import render
from .serializers import Complaintserializer
from .models import Complaint
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(['get','POST'])

def complaint_list(request):
    #GET
    if request.method == 'GET':
        complaints=Complaint.objects.all()
        serializer=Complaintserializer(complaints,many=True)
        return Response(serializer.data)
    
    #POST
    if request.method == 'POST':
        serializer=Complaintserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
