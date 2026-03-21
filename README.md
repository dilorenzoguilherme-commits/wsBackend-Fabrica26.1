# 🚀 Projeto Fábrica de Software - Backend Django

Este projeto é uma API de gerenciamento de clientes e pedidos, desenvolvida com Django e Django Rest Framework, incluindo diferenciais de containerização, integração externa e interface web.

---

## 🛠️ Tecnologias Utilizadas
* **Python 3.11**
* **Django & Django Rest Framework** (API & Autenticação)
* **SQLite** (Banco de dados padrão)
* **Docker & Docker Compose** (Containerização)
* **Bootstrap 5** (Interface Visual)
* **Requests** (Integração com API externa de Câmbio)

---

## ✨ Diferenciais Implementados (Conforme Requisitos)
✅ **Docker & Docker-Compose:** O projeto está pronto para rodar em containers.
✅ **Interface Web (Jinja/HTML/CSS):** Dashboard funcional para visualização de dados.
✅ **Integração Externa:** Consumo da API AwesomeAPI para cotação do dólar em tempo real.
✅ **Tokens de Autenticação:** Segurança nas rotas da API.
✅ **Commits Semânticos:** Histórico de alterações organizado e padronizado.
✅ **Documentação:** README completo com instruções de uso.

---

## 📦 Como Rodar o Projeto

### Opção 1: Localmente (venv)
1. Clone o repositório: `git clone https://github.com/SEU_USUARIO/wsBackend-Fabrica26.1.git`
2. Crie a venv: `python -m venv venv`
3. Ative a venv: `.\venv\Scripts\activate`
4. Instale as dependências: `pip install -r requirements.txt`
5. Rode as migrações: `python manage.py migrate`
6. Inicie o servidor: `python manage.py runserver`

### Opção 2: Com Docker (Recomendado)
Se você tiver o Docker instalado, basta rodar:
```bash
docker-compose up --build

```

## 🔗 Endpoints Principais (Onde acessar)

Com o servidor rodando, você pode testar as seguintes funcionalidades:

* **🏠 Home (Dashboard):** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)  
  *(Interface visual com a cotação do dólar)*
  
* **👥 API de Clientes:** [http://127.0.0.1:8000/api/clientes/](http://127.0.0.1:8000/api/clientes/)  
  *(Listagem e cadastro de clientes no formato JSON)*
  
* **💵 Cotação Dólar (JSON):** [http://127.0.0.1:8000/api/cotacao/](http://127.0.0.1:8000/api/cotacao/)  
  *(Dados puros vindos da API externa)*
  
* **🛡️ Painel Admin:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)  
  *(Gerenciamento interno do Django)*

---
