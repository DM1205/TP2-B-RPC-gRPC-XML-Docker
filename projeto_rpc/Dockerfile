# Usa a imagem oficial do Python, otimizada
FROM python:3.10-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia o ficheiro de requisitos (agora com menos dependências)
COPY requirements.txt .

# Instala as dependências, incluindo as necessárias para lxml (compilação C)
RUN apt-get update && apt-get install -y \
    libxml2-dev libxslt1-dev \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copia todos os ficheiros necessários para o funcionamento do servidor RPC:
COPY servidor_rpc.py .
COPY cliente_rpc.py .
COPY sales_data.xml .
COPY sales_data.xsd .

# O servidor XML-RPC corre na porta 9000.
EXPOSE 9000

# Comando para iniciar o servidor quando o container arranca
CMD ["python", "servidor_rpc.py"]