import requests

cardapio = {
    1: {'nome': 'Hambúrguer', 'preco': 15.0},
    2: {'nome': 'Pizza', 'preco': 25.0},
    3: {'nome': 'Refrigerante', 'preco': 5.0},
    4: {'nome': 'Suco Natural', 'preco': 7.0},
    5: {'nome': 'Batata Frita', 'preco': 10.0}
}

API_URL = "https://68c9628cceef5a150f64a0b6.mockapi.io/restaurante" 

def mostrar_cardapio():
    print("=== Cardápio ===")
    for codigo, item in cardapio.items():
        print(f"{codigo} - {item['nome']} - R$ {item['preco']:.2f}")

def fazer_pedido():
    mostrar_cardapio()
    try:
        escolha = int(input("Escolha o número do item que deseja pedir: "))
        if escolha not in cardapio:
            print("Opção inválida!")
            return
        nome_cliente = input("Digite seu nome: ")
        
        pedido = {
            "cliente": nome_cliente,
            "item": cardapio[escolha]['nome'],
            "preco": cardapio[escolha]['preco']
        }

        resposta = requests.post(API_URL, json=pedido)

        if resposta.status_code == 200 or resposta.status_code == 201:
            print("Pedido enviado com sucesso!")
        else:
            print(f"Erro ao enviar pedido. Status code: {resposta.status_code}")
            print("Resposta da API:", resposta.text)

    except ValueError:
        print("Por favor, digite um número válido!")

if __name__ == "__main__":
    fazer_pedido()
