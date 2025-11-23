from xmlrpc.server import SimpleXMLRPCServer
from lxml import etree

XML_FILE = 'sales_data.xml'

def parse_xml_data():
    """Lê e processa os dados do XML."""
    try:
        tree = etree.parse(XML_FILE)
        root = tree.getroot()
        vendas_data = []
        for venda in root.findall('.//venda'):
            record = {}
            for child in venda:
                # Extrai o nome da tag e o texto.
                record[child.tag] = child.text.strip() if child.text else None

            try:
                # Converte valores numéricos para cálculo.
                record['total'] = float(record.get('total', 0.0))
                record['quantity'] = int(record.get('quantity', 0))
            except (ValueError, TypeError):
                # Trata vendas com dados numéricos inválidos.
                record['total'] = 0.0
                record['quantity'] = 0

            vendas_data.append(record)
        return root, vendas_data
    except Exception as e:
        print(f"Erro ao analisar o ficheiro XML: {e}")
        return None, []


def get_sales_count():
    """1. Conta o número total de registos de vendas."""
    root, _ = parse_xml_data()
    return len(root.findall('.//venda')) if root is not None else 0


def get_max_individual_sale():
    """2. Encontra a venda individual de maior valor (total)."""
    _, vendas_data = parse_xml_data()
    if not vendas_data:
        return {"data": "N/A", "produto": "N/A", "total": 0.0}

    # Encontra a venda com o valor total máximo.
    max_sale = max(vendas_data, key=lambda x: x['total'])

    return {
        "data": max_sale.get('date'),
        "produto": max_sale.get('product_line'),
        "total": max_sale.get('total')
    }


def get_busiest_day():
    """3. Encontra a data com o maior número de vendas (contagem)."""
    _, vendas_data = parse_xml_data()

    if not vendas_data:
        return {"data": "N/A", "contagem": 0}

    # Agrupa por data e conta o número de vendas.
    sales_by_date = {}
    for venda in vendas_data:
        date = venda.get('date')
        if date:
            sales_by_date[date] = sales_by_date.get(date, 0) + 1

    if not sales_by_date:
        return {"data": "N/A", "contagem": 0}

    # Encontra o dia com a contagem máxima.
    busiest_day = max(sales_by_date, key=sales_by_date.get)
    return {
        "data": busiest_day,
        "contagem": sales_by_date[busiest_day]
    }


def get_product_with_max_volume():
    """4. Encontra o produto com o maior volume (quantidade) total vendido."""
    _, vendas_data = parse_xml_data()

    if not vendas_data:
        return {"produto": "N/A", "volume": 0}

    # Agrupa por linha de produto e soma a quantidade.
    volume_by_product = {}
    for venda in vendas_data:
        produto = venda.get('product_line')
        quantity = venda.get('quantity')
        if produto and quantity is not None:
            volume_by_product[produto] = volume_by_product.get(produto, 0) + quantity

    if not volume_by_product:
        return {"produto": "N/A", "volume": 0}

    # Encontra o produto com o volume máximo.
    max_volume_product = max(volume_by_product, key=volume_by_product.get)
    return {
        "produto": max_volume_product,
        "volume": volume_by_product[max_volume_product]
    }


def get_warehouse_max_revenue():
    """5. Encontra o armazém com a maior receita total."""
    _, vendas_data = parse_xml_data()

    if not vendas_data:
        return {"armazem": "N/A", "receita": 0.0}

    # Agrupa por armazém e soma o total.
    revenue_by_warehouse = {}
    for venda in vendas_data:
        armazem = venda.get('warehouse')
        total = venda.get('total')
        if armazem and total is not None:
            revenue_by_warehouse[armazem] = revenue_by_warehouse.get(armazem, 0.0) + total

    if not revenue_by_warehouse:
        return {"armazem": "N/A", "receita": 0.0}

    # Encontra o armazém com a receita máxima.
    max_revenue_warehouse = max(revenue_by_warehouse, key=revenue_by_warehouse.get)
    return {
        "armazem": max_revenue_warehouse,
        "receita": revenue_by_warehouse[max_revenue_warehouse]
    }


# Configuração do servidor
server = SimpleXMLRPCServer(('0.0.0.0', 9000))
print("Servidor XML-RPC de Vendas de Partes de Motas a correr na porta 9000...")

# Registo das funções RPC
server.register_function(get_sales_count, 'get_sales_count')
server.register_function(get_max_individual_sale, 'get_max_individual_sale')
server.register_function(get_busiest_day, 'get_busiest_day')
server.register_function(get_product_with_max_volume, 'get_product_with_max_volume')
server.register_function(get_warehouse_max_revenue, 'get_warehouse_max_revenue')

server.serve_forever()