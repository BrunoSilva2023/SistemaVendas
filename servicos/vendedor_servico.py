from repositorios.vendedor_repositorio import inserir_vendedor, buscar_vendedor_por_cpf


def cadastrar_vendedor(nome, cpf, data_nascimento, data_admissao, telefone, cep, logradouro, numero, bairro, cidade, uf):

    nome = nome.strip()
    if nome == "":
        raise ValueError ("Informe o nome do vendedor")

    cpf = cpf.replace(".", "").replace("-", "")
    if len(cpf) != 11 or not cpf.isdigit():
        raise ValueError("CPF inválido: informe somente os 11 dígitos")

    if buscar_vendedor_por_cpf(cpf):
        raise ValueError("Vendedor já cadastrado")    
    inserir_vendedor(nome, cpf, data_nascimento, data_admissao, telefone, cep, logradouro, numero, bairro, cidade, uf)




    