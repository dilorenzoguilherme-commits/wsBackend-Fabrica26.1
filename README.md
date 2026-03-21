# 🚀 Projeto Fábrica de Software - Backend Django

Este projeto é uma solução completa de gerenciamento de clientes e pedidos. O diferencial está no seu **Dashboard inteligente**, que integra dados internos com APIs externas de câmbio para realizar conversões monetárias automáticas.

---

## 🛠️ Tecnologias Utilizadas
* **Python 3.11**
* **Django & Django Rest Framework** (API, ORM e Autenticação)
* **SQLite** (Banco de dados leve e eficiente)
* **Docker & Docker Compose** (Containerização completa)
* **Bootstrap 5** (Interface UI/UX responsiva)
* **Requests** (Consumo da AwesomeAPI para cotação do dólar)

---

## ✨ Diferenciais Implementados
✅ **Docker Ready:** Deploy simplificado via containers.
✅ **Dashboard de Conversão:** Interface web que lista pedidos e converte valores para USD em tempo real.
✅ **Integração com API Externa:** Busca automática da cotação do dólar (BID).
✅ **Arquitetura Escalável:** Uso de ViewSets e Serializers para uma API limpa.
✅ **Commits Semânticos:** Histórico de desenvolvimento seguindo padrões de mercado.

---

## 📦 Como Rodar o Projeto

### Opção 1: Localmente (venv)
1. Clone o repositório: `git clone https://github.com/SEU_USUARIO/wsBackend-Fabrica26.1.git`
2. Crie e ative a venv: `python -m venv venv` -> `.\venv\Scripts\activate`
3. Instale as dependências: `pip install -r requirements.txt`
4. Rode as migrações e o servidor: `python manage.py migrate` -> `python manage.py runserver`
> **💡 Dica Importante:** Para acessar o Painel Admin e gerenciar os dados, você precisará criar um usuário administrador executando o comando: `python manage.py createsuperuser`
### Opção 2: Com Docker (Recomendado)
```bash
```
docker-compose up --build

## 🔗 Endpoints Principais (Onde acessar)

Com o servidor rodando, você pode testar as seguintes funcionalidades:

* **🏠 Home (Dashboard):** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)  
  *(Interface visual com a cotação do dólar e calculadora de conversão BRL/USD)*

* **👥 API de Clientes:** [http://127.0.0.1:8000/api/clientes/](http://127.0.0.1:8000/api/clientes/)  
  *(Listagem e cadastro de clientes no formato JSON)*

* **📦 API de Pedidos:** [http://127.0.0.1:8000/api/pedidos/](http://127.0.0.1:8000/api/pedidos/)  
  *(Gerenciamento de pedidos com integração de valores)*

* **💵 Cotação Dólar (JSON):** [http://127.0.0.1:8000/api/cotacao/](http://127.0.0.1:8000/api/cotacao/)  
  *(Dados puros vindos da API externa)*

* **🛡️ Painel Admin:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)  
  *(Gerenciamento total do banco de dados)*
