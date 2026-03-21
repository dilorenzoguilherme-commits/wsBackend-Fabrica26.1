from django.shortcuts import render
import requests
from .models import Pedido, Cliente 
from rest_framework import viewsets
from .serializers import ClienteSerializer, PedidoSerializer  # ADICIONADO PedidoSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

def home_view(request):
    """
    Esta função é o cérebro da página inicial. 
    Busca o dólar, pega os pedidos e faz a conversão.
    """
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
    
    try:
        response = requests.get(url)
        data = response.json()
        cotacao_string = data['USDBRL']['bid']
        cotacao_num = float(cotacao_string)
    except Exception:
        cotacao_num = 1.0 

    pedidos_do_banco = Pedido.objects.all()

    for p in pedidos_do_banco:
        p.valor_usd = float(p.valor) / cotacao_num

    return render(request, 'home.html', {
        'valor_dolar': f"{cotacao_num:.2f}",
        'pedidos': pedidos_do_banco
    })

# --- APIs JSON ---

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

# ADICIONADO: Esta é a classe que estava faltando e causando o erro!
class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer

@api_view(['GET'])
def get_cotacao_dolar(request):
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
    response = requests.get(url)
    return Response(response.json())