from django.shortcuts import render
from api.models import User ,Todo

from api.serializer import MyTokenObtainPairSerializer,RegisterSerializer,TodoSerializer


from rest_framework.decorators import api_view 
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import generics
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework import status
from rest_framework.decorators import permission_classes

# Create your views here.


class MyTokenObtainPairView(TokenObtainPairView):
     serializer_class = MyTokenObtainPairSerializer

class RegisterView (generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer



@api_view(["GET"])
def getRoutes(request):
     routes =[
        '/api/token/',
        '/api/register/',
        '/api/token/refresh/'
     ]
     return routes


@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def testEndPoint(request):
     if request.method == "GET":
        data = f"Congratulation {request.user}, your API just responded to GET request"
        return Response({'response': data}, status=status.HTTP_200_OK)
     
     elif request.method == "POST":
        text = "Hello buddy"
        data = f'Congratulation your API just responded to POST request with text: {text}'
        return Response({'response': data}, status=status.HTTP_200_OK)
     
     return Response({},status.HTTP_400_BAD_REQUEST)


class TODOListView(generics.ListAPIView):
    query =Todo.objects.all()
    serializer_class =TodoSerializer

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        user = User.objects.get(id=user_id)

        todo = Todo.objects.filter(user=user) 
        return todo
    


class TODODetailView(generics.RetrieveUpdateAPIView):
    serializer_class =TodoSerializer


    def get_object(self):
        user_id = self.kwargs['user_id']
        todo_id = self.kwargs['todo_id']

        user = User.objects.get(id=user_id)
        todo = Todo.objects.get(id=todo_id, user=user)

        return todo
    

class TODOMarkAsCompleted(generics.RetrieveUpdateDestroyAPIView):
    serializer_class =TodoSerializer

    def get_object(self):
        user_id = self.kwargs['user_id']
        todo_id = self.kwargs['todo_id']

        user = User.objects.get(id=user_id)
        todo = Todo.objects.get(id=todo_id, user=user)

        todo.completed = True
        todo.save()

        return todo