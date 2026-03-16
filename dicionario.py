#11
contato = {
    "nome": "João",
    "telefone": "99999-9999",
    "email": "joao@email.com",
    "cidade": "Rio de Janeiro"
}

for chave, valor in contato.items():
    print(chave, ":", valor)

contato["instagram"] = "@joao_exemplo"

del contato["telefone"]

if "email" in contato:
    print("O contato possui email cadastrado.")

#12
frase = "a rata roeu a roupa do rei de roma"

palavras = frase.split()

contagem = {}

for palavra in palavras:
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1

print(contagem)

#13
turma = {
    "Ana": [8.0, 7.5, 9.0],
    "": [5.0, 6.0, 5.5],
    "Carlos": [7.0, 8.0, 6.5],
    "Daniela": [4.0, 5.0, 4.5]
}

for aluno, notas in turma.items():
    media = sum(notas) / len(notas)

    if media >= 6:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    print(f"{aluno} – Média: {media:.1f} – Situação: {situacao}")


#14
info1 = {'nome': 'Notebook', 'preco': 3500.00}
info2 = {'marca': 'TechBrand', 'estoque': 15}


produto = {**info1, **info2}


produto['preco'] = 3200.00

print(produto)

#15
def adicionar_contato(agenda, nome, telefone):
    agenda[nome] = telefone

def buscar_contato(agenda, nome):
    if nome in agenda:
        print(agenda[nome])
    else:
        print("Não encontrado")

def remover_contato(agenda, nome):
    if nome in agenda:
        del agenda[nome]

def listar_contatos(agenda):
    for nome in sorted(agenda.keys()):
        print(nome, "-", agenda[nome])


agenda = {}

adicionar_contato(agenda, "Ana", "1111-1111")
adicionar_contato(agenda, "Bruno", "2222-2222")
adicionar_contato(agenda, "Carlos", "3333-3333")
adicionar_contato(agenda, "Daniela", "4444-4444")

print("Buscar contato:")
buscar_contato(agenda, "Ana")

print("\nLista de contatos:")
listar_contatos(agenda)

print("\nRemovendo Carlos")
remover_contato(agenda, "Carlos")

print("\nLista final:")
listar_contatos(agenda)


