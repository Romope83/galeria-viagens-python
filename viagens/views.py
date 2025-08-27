from django.shortcuts import render, get_object_or_404
from .models import Viagem


def home(request):
    viagens = Viagem.objects.all()
    return render(request, 'viagens/home.html', {'viagens': viagens})

def viagem_detalhe(request, id):
    viagem = get_object_or_404(Viagem, pk = id)
    context={
        'viagem': viagem,
    }
    return render(request, 'viagens/viagem_detalhe.html', context)

def pesquisar_viagens(request):
    query = request.GET.get('q')
    resultados = []

    if query:
        resultados = Viagem.objects.filter(titulo__icontains=query)

    context = {
        'query': query,
        'resultados': resultados,
    }
    return render(request, 'viagens/pesquisa.html', context)