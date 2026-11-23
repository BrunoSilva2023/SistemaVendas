from repositorios.loja_repositorio import buscar_loja, inserir_loja

def cadastrar_loja (nome, cnpj, endereco, telefone, cep):
    if buscar_loja() is not None:
        raise ValueError("Já existe uma loja cadastrada.")
    inserir_loja(nome, cnpj, endereco, telefone, cep)