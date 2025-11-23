# Usa a imagem oficial do Python
FROM python:3.10-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia o ficheiro de requisitos
COPY requirements.txt .

# Instala as dependências (lxml e gRPC)
RUN apt-get update && apt-get install -y \
    libxml2-dev libxslt1-dev \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copia todos os ficheiros necessários:
COPY servidor_grpc.py .
COPY cliente_grpc.py .
COPY vendas_pb2.py .
COPY vendas_pb2_grpc.py .
COPY sales_data.xml .
COPY vendas.proto .

# O gRPC server corre na porta 9000.
EXPOSE 9000

# Comando para iniciar o servidor
CMD ["python", "servidor_grpc.py"]