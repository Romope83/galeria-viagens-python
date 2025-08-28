from django.shortcuts import render, get_object_or_404
from .models import Viagem, Tipo


def home(request):
    viagens = Viagem.objects.all()
    
    tipos = Tipo.objects.all()

    dicionario_tipos = {tipo.id: tipo.nome for tipo in tipos}
    

    contexto = {
        'viagens': viagens,
        'dicionario_tipos': dicionario_tipos,
    }
    
    return render(request, 'viagens/home.html', contexto)

def viagem_detalhe(request, id):
    viagem = get_object_or_404(Viagem, pk = id)
    context={
        'viagem': viagem,
    }
    return render(request, 'viagens/viagem_detalhe.html', context)


def pesquisar_viagens(request):

    viagens_filtradas = Viagem.objects.all()
    if request.method == 'POST':
        lugar_selecionado = request.POST.get('lugar')
        preco_selecionado = request.POST.get('preco')
        estilos_selecionados = request.POST.getlist('estilos[]')

    if lugar_selecionado:
        viagens_filtradas = viagens_filtradas.filter(destino=lugar_selecionado)

    if preco_selecionado:
        viagens_filtradas = viagens_filtradas.filter(preco=preco_selecionado)

    if estilos_selecionados:
        viagens_filtradas = viagens_filtradas.filter(tipos__id__in=estilos_selecionados).distinct()
                
    context = {
        'viagens': viagens_filtradas,
    }
    return render(request, 'viagens/pesquisa.html', context)