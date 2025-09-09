from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Auth Demo 🚀 Backend is running correctly.")
