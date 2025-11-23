import xmlrpc.client
import sys

PROXY_URL = "http://servidor_rpc:9000/"

def menu():
    print("\n--- Menu RPC - Vendas de Partes de Motas ---")
    print("1. Número total de vendas")
    print("2. Maior venda individual")
    print("3. Data com mais vendas")
    print("4. Produto com maior volume vendido")
    print("5. Armazém com maior receita")
    print("0. Sair")
    print("------------------------------------------")


def handle_rpc_call(proxy, method_name, *args):
    """Função para lidar com chamadas RPC e erros."""
    try:
        method = getattr(proxy, method_name)
        return method(*args)
    except xmlrpc.client.Fault as e:
        print(f"\n[ERRO DE SERVIDOR RPC] Falha na chamada {method_name}: {e.faultString}")
        return None
    except ConnectionRefusedError:
        print(f"\n[ERRO DE CONEXÃO] O servidor RPC não está ativo ou a porta está errada.")
        return None
    except Exception as e:
        print(f"\n[ERRO RPC] Ocorreu um erro inesperado: {e}")
        return None


def main():
    try:
        # A conexão ServerProxy URL para o Docker
        proxy = xmlrpc.client.ServerProxy(PROXY_URL)
    except OSError as e:
        print(f"\n[ERRO CRÍTICO DE PROTOCOLO] Falha ao criar o proxy RPC: {e}. Verifique o URL: {PROXY_URL}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERRO DE INICIALIZAÇÃO] Não foi possível criar o proxy RPC: {e}")
        sys.exit(1)

    while True:
        menu()
        opcao = input("Escolha a opção: ")

        if opcao == "1":
            resultado = handle_rpc_call(proxy, 'get_sales_count')
            if resultado is not None:
                print(f"\nTotal de Vendas Registadas: {resultado}")

        elif opcao == "2":
            resp = handle_rpc_call(proxy, 'get_max_individual_sale')
            if resp:
                print("\n--- Maior Venda Individual ---")
                # ... (resto da lógica)
                print(f"Produto: {resp['produto']}")
                print(f"Data: {resp['data']}")
                print(f"Valor Total: {resp['total']:.2f} €")

        elif opcao == "3":
            resp = handle_rpc_call(proxy, 'get_busiest_day')
            if resp:
                print("\n--- Dia com Mais Vendas ---")
                # ... (resto da lógica)
                print(f"Data: {resp['data']}")
                print(f"Número de Vendas: {resp['contagem']}")

        elif opcao == "4":
            resp = handle_rpc_call(proxy, 'get_product_with_max_volume')
            if resp:
                print("\n--- Produto de Maior Volume ---")
                # ... (resto da lógica)
                print(f"Produto: {resp['produto']}")
                print(f"Quantidade Total: {resp['volume']} unidades")

        elif opcao == "5":
            resp = handle_rpc_call(proxy, 'get_warehouse_max_revenue')
            if resp:
                print("\n--- Armazém de Maior Receita ---")
                # ... (resto da lógica)
                print(f"Armazém: {resp['armazem']}")
                print(f"Receita Total: {resp['receita']:.2f} €")

        elif opcao == "0":
            break
        else:
            print("\nOpção inválida! Por favor, escolha uma opção entre 0 e 5.")

    print("\nPrograma terminado.")


if __name__ == "__main__":
    main()