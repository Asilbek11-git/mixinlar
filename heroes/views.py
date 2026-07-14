from django.shortcuts import render
from .models import Hero
from .serializers import HeroSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import Http404
from rest_framework import generics, mixins


"""
class HeroDetail(APIView):
    def get_object(self,pk):
        try:
            return Hero.objects.get(pk=pk)
        except Hero.DoesNotExist:
            raise Http404

    
    def get(self,request,pk):
        serializer=HeroSerializer(self.get_object(pk))
        return Response(serializer.data)

    
    def putch(self,request,pk):
        serializer=HeroSerializer(self.get_object(pk),data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)


    def delete(self,request,pk):
        self.get_object(pk).delete()








class HeroList(APIView):
    def get(self, request,pk=None):
        hero=Hero.objects.all()
        serializer=HeroSerializer(hero,many=True)

        return Response({
            "succes":True,
            "massage":"qahramon lar royxati",
            "data":serializer.data,
        })
    

    def  post(self,request):
        serializer=HeroSerializer(data= request.data)
        if serializer.is_valid():
            serializer.save()

            return Response({
            "succes":True,
            "massage":"yangi qahramon qoshildi ",
            "data":serializer.data,

            })
        
        return Response({
        "succes":False,
        "massage":"qahramon qoshilmadi",
        "data":serializer.errors,
        })
"""

"""
class HeroList(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset= Hero.objects.all()
    serializer_class = HeroSerializer


    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)






class HeroDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset=Hero.objects.all()
    serializer_class=HeroSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

        """


class HeroList(generics.ListCreateAPIView):
    queryset=Hero.objects.all()
    serializer_class=HeroSerializer


class HeroDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Hero.objects.all()
    serializer_class=HeroSerializer