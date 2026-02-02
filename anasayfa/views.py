from django.http import HttpResponse

def home(request):
    return HttpResponse("Merhaba, Besat Django çalışıyor!")  

# bu proje sjango projesine eğitim için yapıldı