
from django.contrib import admin
from django.urls import path
from todos.views import personagem_lista, personagem_novo

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', personagem_novo, name="formulario"),
    path('lista/', personagem_lista, name="lista")
    
]
