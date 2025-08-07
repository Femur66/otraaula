from django.shortcuts import render, redirect
from agenda.models import Produto

# Create your views here.

def novo_produto(request):
    if request.method =='POST':
        nome = request.POST.get('nome')
        estoque = request.POST.get('estoque')
        Produto.novo(nome, estoque)
        return redirect('index')
    return render(request, 'add_produto.html')

def index(request):
    produtos = Produto.listar()
    return render(request, 'index.html', {'produtos': produtos})

def apagar_produto(request, id):
    Produto.deletar(id)
    return redirect('index')

def vender(request, id):
    contatos = Produto.objects.get(id=id)
    if contatos.estoque > 0:
        contatos.estoque = contatos.estoque - 1
        contatos.save()
        return redirect('index')
    else:
        return redirect('index')