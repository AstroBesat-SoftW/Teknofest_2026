from django.contrib import admin
from django.urls import path
from anasayfa.views import home  # <-- views dosyanı import et

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),  # '' <-- Boş tırnak ana sayfa demektir
]


