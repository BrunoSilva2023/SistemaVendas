import customtkinter as ctk
from telas.tela_loja import TelaLoja

class TelaMenu(ctk.CTkFrame):
    def __init__(self, master, janela):
        super().__init__(master, fg_color="transparent")
        self.janela = janela
        titulo = ctk.CTkLabel(self, text="Sistema de vendas",
                              font=ctk.CTkFont(size=20, weight="bold"))
        titulo.pack(pady=(40, 20))

        grade = ctk.CTkFrame(self, fg_color="transparent")
        grade.pack(pady=(40, 20))

        self.criar_botao(grade, "Loja", 0, 0, self.abrir_loja)

        self.criar_botao(grade, "Vendedor", 0, 1, None)
        self.criar_botao(grade, "Produto", 1, 0, None)
        self.criar_botao(grade, "Estoque", 1, 1, None)
        self.criar_botao(grade, "Venda", 2, 0, None)

    def criar_botao(self, pai, texto, row, column, command):
        botao = ctk.CTkButton(pai, text=texto, width=200, height=150, font=ctk.CTkFont(size=14, weight="bold"), command=command,state="normal" if command else "disabled")
        botao.grid(row=row, column=column, padx=10, pady=10)

    def abrir_loja(self):
        self.janela.mostrar_tela(TelaLoja)