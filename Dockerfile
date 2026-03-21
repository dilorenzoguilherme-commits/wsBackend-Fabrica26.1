# 1. Usa uma imagem oficial do Python (versão leve/slim)
FROM python:3.11-slim

# 2. Define a pasta de trabalho dentro do container
WORKDIR /app

# 3. Impede que o Python gere arquivos .pyc e permite logs em tempo real
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# 4. Instala as dependências do sistema (necessárias para o Django/Postgres se houver)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 5. Copia o arquivo de requisitos e instala as bibliotecas
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# 6. Copia todo o código do projeto para dentro do container
COPY . .

# 7. Expõe a porta que o Django usa
EXPOSE 8000

# 8. Comando para rodar o servidor ao ligar o container
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]