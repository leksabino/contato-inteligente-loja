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
        print(item["nome"], "- R$", item["preco"])

def responder_faq(pergunta):
    pergunta = pergunta.lower()
    if pergunta in faq:
        print(faq[pergunta])
    else:
        print("Vou passar você para um atendente humano.")

mostrar_catalogo()
print("")
responder_faq("horario")