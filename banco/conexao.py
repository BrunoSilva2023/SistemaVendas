import sqlite3


def conectar():
    conexao = sqlite3.connect("vendas.db")
    return conexao