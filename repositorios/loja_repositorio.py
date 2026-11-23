from banco.conexao import conectar

def inserir_loja(nome, cnpj, endereco, telefone, cep):
    conexao = conectar()
    conexao.execute(
        "INSERT INTO lojas (nome, cnpj, endereco, telefone, cep) VALUES (?, ?, ?, ?, ?)", 
        (nome, cnpj, endereco, telefone, cep)
    )
    conexao.commit()
    conexao.close()



def buscar_loja():
    conexao = conectar()
    cursor = conexao.execute("SELECT * FROM lojas LIMIT 1")
    loja = cursor.fetchone()
    conexao.close()
    return loja