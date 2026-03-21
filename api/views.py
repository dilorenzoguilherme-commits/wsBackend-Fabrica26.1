from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Cliente, Pedido
from .serializers import ClienteSerializer, PedidoSerializer

# O ViewSet faz todo o trabalho de listar, criar, ver detalhe, editar e excluir.
class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer


import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def get_cotacao_dolar(request):
    try:
        # 1. Faz a requisição para a API externa
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
        response = requests.get(url)
        data = response.json()

        # 2. Extrai o valor do dólar (bid é o preço de compra)
        valor_dolar = data['USDBRL']['bid']

        # 3. Retorna para o usuário da sua API
        return Response({
            "moeda": "Dólar",
            "valor_reais": valor_dolar,
            "fonte": "AwesomeAPI"
        })
    except Exception as e:
        return Response({"erro": "Não foi possível buscar a cotação"}, status=500)
    
# Adicione este import no topo do arquivo se não tiver:


def home_view(request):
    import requests
    try:
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
        response = requests.get(url)
        data = response.json()
        valor = data['USDBRL']['bid']
    except:
        valor = "Indisponível"

    # O render junta o HTML com os dados do Python (Jinja)
    return render(request, 'home.html', {'valor_dolar': valor})