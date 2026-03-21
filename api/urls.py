from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet, PedidoViewSet, get_cotacao_dolar, home_view

# O Router cria as rotas automaticamente para o CRUD
router = DefaultRouter()
router.register(r'clientes', ClienteViewSet)
router.register(r'pedidos', PedidoViewSet)

urlpatterns = [
    path('', home_view, name='home'),             # Página inicial bonitona (HTML/Jinja)
    path('api/', include(router.urls)),           # CRUD da API (agora em /api/clientes/)
    path('api/cotacao/', get_cotacao_dolar),      # Endpoint JSON da cotação
]