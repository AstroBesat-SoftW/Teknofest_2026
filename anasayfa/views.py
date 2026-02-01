from django.http import HttpResponse

def home(request):
    return HttpResponse("Merhaba, hhhh Django çalışıyor!")  
