from repositorios.loja_repositorio import buscar_loja, inserir_loja, atualizar_loja


def salvar_loja (nome, cnpj, cep, endereco, numero, ddd, telefone):
    nome = nome.strip()
    if not nome:
        raise ValueError("Informe o nome da loja.")
    cnpj = cnpj.strip().replace(".", "").replace("-", "").replace("/", "")
    if not cnpj:
        raise ValueError("Informe o CNPJ da loja.")
    if len(cnpj) != 14 or not cnpj.isdigit():
        raise ValueError("O CNPJ deve ter 14 caracteres numéricos.")

    loja = buscar_loja()
    if loja is None:
        inserir_loja(nome, cnpj, cep, endereco, numero, ddd, telefone)
        return "cadastrada"
    atualizar_loja(loja[0], nome, cnpj, cep, endereco, numero, ddd, telefone)
    return "atualizada"

def obter_loja():
    return buscar_loja()