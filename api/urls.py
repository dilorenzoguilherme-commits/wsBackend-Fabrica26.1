from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet, PedidoViewSet, get_cotacao_dolar

# O Router cria as rotas automaticamente
router = DefaultRouter()
router.register(r'clientes', ClienteViewSet)
router.register(r'pedidos', PedidoViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('cotacao/', get_cotacao_dolar), # Rota para a API externa
]