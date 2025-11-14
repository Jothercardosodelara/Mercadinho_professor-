fornecedores = []

id_fornecedores = 1


def cadastrar_fornecedores(nome:str, cnpj:str, telefone:str):

 global id_fornecedores

 novo_fornecedor = { 
        "id":id_fornecedores,
        "nome": nome,
        "cnpj" : cnpj,
        "telefone" : telefone
 } 

 fornecedores.append(novo_fornecedor)

id_fornecedores = id_fornecedores + 1

print(fornecedores)

def atualizar_fornecedores (nome:str):
    
    for i in fornecedores:
       print(f"id:{i[id]}, nome:{i['nome']}, cnpj:{i['cnpj']},")

cadastrar_fornecedores('Jother', '14142241/00001-25', '(65) 98253-9401')
cadastrar_fornecedores('Joalim', '15142351/00001-35', '(65) 97893-0081')
atualizar_fornecedores()