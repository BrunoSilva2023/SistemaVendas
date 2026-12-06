import customtkinter as ctk
from banco.esquema import criar_tabelas
from telas.janela_principal import JanelaPrincipal

criar_tabelas()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = JanelaPrincipal()
app.mainloop()

