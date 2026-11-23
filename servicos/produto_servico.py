from repositorios.produto_repositorio import inserir_produto, buscar_produto_por_codigo
from utils.dinheiro import reais_para_centavos, centavos_para_reais



def cadastrar_produto(codigo, nome, unidade, descricao, preco, estoque, imagem_caminho):
    codigo = codigo.strip().upper()
    if codigo == "":
        raise ValueError("Código do produto é obrigatório.")
    
    nome = nome.strip()
    if nome == "":
        raise ValueError("Nome do produto é obrigatório.")
    
    unidade = unidade.strip().upper()
    if unidade == "":
        raise ValueError("Unidade do produto é obrigatória.")
    
    preco_centavos = reais_para_centavos(preco)
    if preco_centavos <= 0:
        raise ValueError("Preço do produto deve ser maior que R$ 0,00.")  
   
    try:
        estoque_atual = int(estoque)
    except ValueError:
        raise ValueError("Estoque atual do produto deve ser um número inteiro.")
    if estoque_atual < 0:
        raise ValueError("Estoque atual do produto não pode ser negativo.")


    if buscar_produto_por_codigo(codigo) is not None:
        raise ValueError("Produto com este código já cadastrado")

    inserir_produto(codigo, nome, unidade, descricao, preco_centavos, estoque_atual, imagem_caminho)