from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello! Jenkins automatic trigger is working!")