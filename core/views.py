
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login


def home(request):
    return render(request, 'core/home.html')


def produtos(request):
    return render(request, 'core/produtos.html')


@login_required
def pedidos(request):
    return render(request, 'core/pedidos.html')


def register(request):
    return render(request, 'core/register.html')


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/home/')  # 👈 importante
    else:
        form = AuthenticationForm()

    return render(request, 'core/login.html', {'form': form})
from rest_framework import viewsets
from .models import Produto, Pedido
from .serializers import ProdutoSerializer, PedidoSerializer


class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer


class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer