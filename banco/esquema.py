from banco.conexao import conectar

def criar_tabelas():
    conexao = conectar()
    #Tabela de banco de dados para a loja
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS lojas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cnpj TEXT NOT NULL UNIQUE,
        endereco TEXT,
        numero TEXT,
        ddd TEXT,
        telefone TEXT,
        cep TEXT)
    """)
    #Tabela de banco de dados para os funcionários(Vendedores)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS vendedores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cpf TEXT NOT NULL UNIQUE,
        data_nascimento TEXT NOT NULL,
        data_admissao TEXT NOT NULL,
        logradouro TEXT,
        numero TEXT,
        bairro TEXT,
        cidade TEXT,
        uf TEXT,
        ativo INTEGER NOT NULL DEFAULT 1,
        telefone TEXT,
        cep TEXT)
    """)

    #tabela de banco de dados para os Produtos
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS produtos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT NOT NULL UNIQUE,
        nome TEXT NOT NULL,
        unidade TEXT NOT NULL DEFAULT 'UN',
        descricao TEXT,
        preco_centavos INTEGER NOT NULL  CHECK (preco_centavos > 0),
        estoque_atual INTEGER NOT NULL DEFAULT 0 CHECK(estoque_atual >= 0),
        imagem_caminho TEXT,
        ativo INTEGER NOT NULL DEFAULT 1)
    """)

    conexao.commit()
    conexao.close()