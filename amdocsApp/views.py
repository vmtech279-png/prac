from django.shortcuts import render,HttpResponse

def index(request):
    return HttpResponse('This is himepage')
def contact(request):
   return HttpResponse('amdocsApp.urls')