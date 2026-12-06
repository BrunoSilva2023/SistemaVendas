import customtkinter as ctk
from banco.esquema import criar_tabelas
from telas.tela_loja import TelaLoja

criar_tabelas()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

janela = ctk.CTk()
janela.geometry("1024x700")
TelaLoja(janela).pack(fill="both", expand=True)
janela.mainloop()

