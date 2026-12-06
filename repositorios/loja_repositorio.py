from banco.conexao import conectar

def inserir_loja(nome, cnpj, cep, endereco,numero, ddd, telefone):
    conexao = conectar()
    conexao.execute(
        "INSERT INTO lojas (nome, cnpj, cep, endereco, numero, ddd, telefone) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (nome, cnpj, cep, endereco, numero, ddd, telefone)
    )
    conexao.commit()
    conexao.close()



def buscar_loja():
    conexao = conectar()
    cursor = conexao.execute("SELECT * FROM lojas LIMIT 1")
    loja = cursor.fetchone()
    conexao.close()
    return loja

def atualizar_loja(id_loja, nome, cnpj, cep, endereco, numero, ddd, telefone):
    conexao = conectar()
    conexao.execute(
        "UPDATE lojas SET nome = ?, cnpj = ?, cep = ?, endereco = ?, "
        "numero = ?, ddd = ?, telefone = ? WHERE id = ?"
        , (nome, cnpj, cep, endereco, numero, ddd, telefone, id_loja)
        
    )
    conexao.commit()
    conexao.close()