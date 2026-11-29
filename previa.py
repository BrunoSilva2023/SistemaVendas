import customtkinter as ctk
from telas.tela_loja import TelaLoja

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

janela = ctk.CTk()
janela.geometry("1024x700")
TelaLoja(janela).pack(fill="both", expand=True)
janela.mainloop()
