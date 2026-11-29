from repositorios.loja_repositorio import buscar_loja, inserir_loja

def cadastrar_loja (nome, cnpj, cep, endereco, numero, ddd, telefone):
    nome = nome.strip()
    if not nome:
        raise ValueError("Informe o nome da loja.")
    cnpj = cnpj.strip().replace(".", "").replace("-", "").replace("/", "")
    if not cnpj:
        raise ValueError("Informe o CNPJ da loja.")

    if buscar_loja() is not None:
        raise ValueError("Já existe uma loja cadastrada.")
    inserir_loja(nome, cnpj, cep, endereco, numero, ddd, telefone)