from django.shortcuts import render, redirect
from .forms import PersonagemForm
from .models import Personagem

def personagem_lista(request):
    personagens = Personagem.objects.all()

    return render(request, "todos/lista.html", {
        "personagens": personagens
    })

def personagem_novo(request):
    form = PersonagemForm(request.POST)
    
    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect("lista")
    else:
        form = PersonagemForm()
    return render(request, "todos/formulario.html", {"form": form})