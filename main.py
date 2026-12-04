catalogo = [
    {"nome": "Camiseta", "preco": 59.90},
    {"nome": "Boné", "preco": 39.90},
    {"nome": "Tênis", "preco": 199.90},
]

faq = {
    "horario": "Atendemos das 9h às 18h.",
    "entrega": "Entregamos em todo o Rio de Janeiro.",
    "troca": "Você tem 7 dias para trocar.",
}

def mostrar_catalogo():
    print("=== CATÁLOGO DA LOJA ===")
    for item in catalogo:
        print(f"{item['nome']} - R$ {item['preco']:.2f}")

def responder_faq(pergunta):
    pergunta = pergunta.lower()
    if pergunta in faq:
        print(faq[pergunta])
    else:
        print("Bot: Vou passar você para um atendente humano. Um momento, por favor.")

print("Olá! Sou o contato inteligente da loja.")
print("Digite: catálogo, horario, entrega, troca ou sair")
print("")

while True:
    pergunta = input("Você: ").lower()
    print("")

    if pergunta == "sair":
        print("Bot: Obrigado! Até mais!")
        break
    elif pergunta == "catalogo":
        mostrar_catalogo()
    elif pergunta in faq:
        print("Bot:", faq[pergunta])
    else:
        print("Bot: Vou passar você para um atendente humano. Um momento, por favor.")
    print("")