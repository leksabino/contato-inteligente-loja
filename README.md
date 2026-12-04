# contato-inteligente-loja

Projeto 1 - Um contato inteligente para loja.

Imagine que você entra em uma loja e tem um atendente na porta.
Ele te mostra o que tem pra vender, responde as dúvidas mais comuns
e, quando ele não sabe, ele chama um atendente humano.
É isso que esse projeto faz, só que no chat.

## Exemplo de conversa

Você: catalogo
Bot: Camiseta - R$ 59.90 / Boné - R$ 39.90 / Tênis - R$ 199.90

Você: horario
Bot: Atendemos das 9h às 18h.

Você: pizza
Bot: Vou passar você para um atendente humano. Um momento, por favor.

## O que ele faz

- Mostra o catálogo real da loja, sem inventar produto
- Responde as perguntas que todo mundo faz (FAQ): horário, entrega, troca
- Quando não sabe, passa para um humano (handoff)
- Nunca inventa preço

## O que ele NÃO faz

- Não inventa produto que não existe
- Não inventa preço
- Não finge que é humano

## Como testar, passo a passo

1. Baixe o projeto (clone):
   git clone https://github.com/leksabino/contato-inteligente-loja.git

2. Entre na pasta do projeto:
   cd contato-inteligente-loja

3. Abra no Visual Studio Code:
   code .

4. Dentro do VSC, abra o terminal:
   Clique em Terminal > Novo Terminal

5. Rode o projeto:
   python main.py

6. Teste o bot, digite um por vez:
   catalogo
   horario
   pizza (para ver ele passando para o humano)
   sair