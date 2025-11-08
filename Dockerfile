# Usa a imagem base oficial do Python
FROM python:3.12.3

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Instala o LibreOffice (soffice) e dependências básicas
RUN apt-get update && \
    apt-get install -y --no-install-recommends libreoffice-core libreoffice-writer libreoffice-calc libreoffice-common && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Copia apenas o requirements.txt primeiro (melhora cache do build)
COPY requirements.txt .

# Instala as dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código do projeto
COPY . .

# Define variáveis de ambiente
ENV PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=dj_project.settings

# Copia e prepara o entrypoint
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Define o comando padrão
ENTRYPOINT ["/entrypoint.sh"]
