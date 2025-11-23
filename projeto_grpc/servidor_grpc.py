import grpc
from concurrent import futures
import vendas_pb2
import vendas_pb2_grpc
from lxml import etree
import time
import os

XML_FILE = 'sales_data.xml'


def parse_xml_data():
    """Lê e processa os dados do XML."""
    try:
        tree = etree.parse(XML_FILE)
        root = tree.getroot()
        vendas_data = []
        for venda in root.findall('.//venda'):
            # Usa o nome da tag do XML como chave
            record = {child.tag: child.text.strip() if child.text else None for child in venda}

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


class VendasService(vendas_pb2_grpc.VendasServiceServicer):

    def GetSalesCount(self, request, context):
        """1. Conta o número total de registos de vendas."""
        root, _ = parse_xml_data()
        total = len(root.findall('.//venda')) if root is not None else 0
        return vendas_pb2.SalesCountReply(total=total)

    def GetMaxIndividualSale(self, request, context):
        """2. Encontra a venda individual de maior valor (total)."""
        _, vendas_data = parse_xml_data()

        if not vendas_data:
            return vendas_pb2.MaxSaleReply(date="N/A", product_line="N/A", total=0.0)

        # Encontra a venda com o valor total máximo.
        max_sale = max(vendas_data, key=lambda x: x['total'])

        return vendas_pb2.MaxSaleReply(
            date=max_sale.get('date', "N/A"),
            product_line=max_sale.get('product_line', "N/A"),
            total=max_sale.get('total', 0.0)
        )

    def GetBusiestDay(self, request, context):
        """3. Encontra a data com o maior número de vendas (contagem)."""
        _, vendas_data = parse_xml_data()
        sales_by_date = {}
        for venda in vendas_data:
            date = venda.get('date')
            if date:
                sales_by_date[date] = sales_by_date.get(date, 0) + 1

        if not sales_by_date:
            return vendas_pb2.BusiestDayReply(date="N/A", count=0)

        # Encontra o dia com a contagem máxima.
        busiest_day = max(sales_by_date, key=sales_by_date.get)
        return vendas_pb2.BusiestDayReply(date=busiest_day, count=sales_by_date[busiest_day])

    def GetProductWithMaxVolume(self, request, context):
        """4. Encontra o produto com o maior volume (quantidade) total vendido."""
        _, vendas_data = parse_xml_data()
        volume_by_product = {}
        for venda in vendas_data:
            produto = venda.get('product_line')
            quantity = venda.get('quantity')

            if produto and quantity is not None:
                volume_by_product[produto] = volume_by_product.get(produto, 0) + quantity

        if not volume_by_product:
            return vendas_pb2.MaxVolumeReply(product_line="N/A", volume=0)

        # Encontra o produto com o volume máximo.
        max_volume_product = max(volume_by_product, key=volume_by_product.get)
        return vendas_pb2.MaxVolumeReply(product_line=max_volume_product, volume=volume_by_product[max_volume_product])

    def GetWarehouseMaxRevenue(self, request, context):
        """5. Encontra o armazém com a maior receita total."""
        _, vendas_data = parse_xml_data()
        revenue_by_warehouse = {}
        for venda in vendas_data:
            armazem = venda.get('warehouse')
            total = venda.get('total')

            if armazem and total is not None:
                revenue_by_warehouse[armazem] = revenue_by_warehouse.get(armazem, 0.0) + total

        if not revenue_by_warehouse:
            return vendas_pb2.WarehouseRevenueReply(warehouse="N/A", revenue=0.0)

        # Encontra o armazém com a receita máxima.
        max_revenue_warehouse = max(revenue_by_warehouse, key=revenue_by_warehouse.get)
        return vendas_pb2.WarehouseRevenueReply(
            warehouse=max_revenue_warehouse,
            revenue=revenue_by_warehouse[max_revenue_warehouse]
        )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    vendas_pb2_grpc.add_VendasServiceServicer_to_server(VendasService(), server)
    server.add_insecure_port('[::]:9000')
    print(f"Servidor gRPC ativo na porta 9000. PID: {os.getpid()}")
    server.start()

    try:
        # Mantém o processo principal a correr
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)


if __name__ == '__main__':
    serve()