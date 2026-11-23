from banco.conexao import conectar


def inserir_produto (codigo, nome, unidade, descricao, preco_centavos, estoque_atual, imagem_caminho):
    conexao = conectar()
    conexao.execute("""
        INSERT INTO produtos (codigo, nome, unidade, descricao, preco_centavos, estoque_atual, imagem_caminho)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (codigo, nome, unidade, descricao, preco_centavos, estoque_atual, imagem_caminho))
    conexao.commit()
    conexao.close()

def buscar_produto_por_codigo(codigo):
    conexao = conectar()
    cursor = conexao.execute("""
        SELECT * FROM produtos WHERE codigo = ?
    """, (codigo,))
    produto = cursor.fetchone()
    conexao.close()
    return produto