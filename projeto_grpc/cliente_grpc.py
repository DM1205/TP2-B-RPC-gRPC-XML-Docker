import grpc
import vendas_pb2
import vendas_pb2_grpc
import sys


def menu():
    print("\n--- Menu gRPC - Vendas de Partes de Motas ---")
    print("1. Número total de vendas")
    print("2. Maior venda individual")
    print("3. Data com mais vendas")
    print("4. Produto com maior volume vendido")
    print("5. Armazém com maior receita")
    print("0. Sair")
    print("------------------------------------------")


def main():
    try:
        # Aumentar o timeout para evitar erro imediato de conexão
        channel = grpc.insecure_channel('servidor_grpc:9000',
                                        options=[('grpc.enable_http_proxy', 0), ('grpc.default_authority', ''),
                                                 ('grpc.keepalive_timeout_ms', 10000)])
        stub = vendas_pb2_grpc.VendasServiceStub(channel)

        # Pequeno teste para verificar a conexão imediatamente
        grpc.channel_ready_future(channel).result(timeout=5)

    except grpc.FutureTimeoutError:
        print("\n[ERRO DE CONEXÃO] Não foi possível conectar ao servidor gRPC em localhost:9000.")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERRO DE CONEXÃO] {e}")
        sys.exit(1)

    while True:
        menu()
        opcao = input("Escolha a opção: ")

        try:
            if opcao == "1":
                resposta = stub.GetSalesCount(vendas_pb2.Empty())
                print(f"\nTotal de Vendas Registadas: {resposta.total}")

            elif opcao == "2":
                resp = stub.GetMaxIndividualSale(vendas_pb2.Empty())
                print("\n--- Maior Venda Individual ---")
                print(f"Produto: {resp.product_line}")
                print(f"Data: {resp.date}")
                print(f"Valor Total: {resp.total:.2f} €")

            elif opcao == "3":
                resp = stub.GetBusiestDay(vendas_pb2.Empty())
                print("\n--- Dia com Mais Vendas ---")
                print(f"Data: {resp.date}")
                print(f"Número de Vendas: {resp.count}")

            elif opcao == "4":
                resp = stub.GetProductWithMaxVolume(vendas_pb2.Empty())
                print("\n--- Produto de Maior Volume ---")
                print(f"Produto: {resp.product_line}")
                print(f"Quantidade Total: {resp.volume} unidades")

            elif opcao == "5":
                resp = stub.GetWarehouseMaxRevenue(vendas_pb2.Empty())
                print("\n--- Armazém de Maior Receita ---")
                print(f"Armazém: {resp.warehouse}")
                print(f"Receita Total: {resp.revenue:.2f} €")

            elif opcao == "0":
                break
            else:
                print("\nOpção inválida! Por favor, escolha uma opção entre 0 e 5.")

        except grpc.RpcError as e:
            print(f"\n[ERRO gRPC] Falha na chamada de função: {e.details()}")

    print("\nPrograma terminado.")


if __name__ == "__main__":
    main()