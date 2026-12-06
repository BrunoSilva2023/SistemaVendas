from banco.conexao import conectar

def inserir_vendedor(nome, cpf, data_nascimento, data_admissao, telefone,
                     cep, logradouro, numero, bairro, cidade, uf):
    conexao = conectar()
    conexao.execute(
        "INSERT INTO vendedores (nome, cpf, data_nascimento, data_admissao, telefone,cep, logradouro, numero, bairro, cidade, uf) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) ", 
        (nome, cpf, data_nascimento, data_admissao, telefone, cep, logradouro, numero, bairro, cidade, uf)
    )

    conexao.commit()
    conexao.close()

def buscar_vendedor_por_cpf(cpf):
    conexao = conectar()
    cursor = conexao.execute("SELECT * FROM vendedores WHERE cpf = ?", (cpf,))
    vendedor = cursor.fetchone()
    conexao.close()
    return vendedor

def listar_vendedores():
    conexao = conectar()
    cursor = conexao.execute("SELECT * FROM vendedores ORDER BY nome")
    vendedores = cursor.fetchall()
    conexao.close()
    return vendedores


def atualizar_vendedor(id_vendedor, nome, cpf, data_nascimento, data_admissao,
                       telefone, cep, logradouro, numero, bairro, cidade, uf):
    conexao = conectar()
    conexao.execute(
        "UPDATE vendedores SET nome = ?, cpf = ?, data_nascimento = ?, data_admissao = ?, telefone = ?, cep = ?, logradouro = ?, numero = ?, bairro = ?, cidade = ?, uf = ? "
        "WHERE id = ?",
        (nome, cpf, data_nascimento, data_admissao, telefone, cep, logradouro, numero, bairro, cidade, uf, id_vendedor)
    )
    conexao.commit()
    conexao.close()