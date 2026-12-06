import customtkinter as ctk
from telas.tela_menu import TelaMenu


class JanelaPrincipal(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Vendas")
        self.geometry("1280x720")

        self.conteudo = ctk.CTkFrame(self, fg_color="transparent")
        self.conteudo.pack(fill="both", expand=True)

        self.mostrar_menu()

    def mostrar_menu(self):
        self.mostrar_tela(TelaMenu)

    def mostrar_tela(self, classe_tela):
        for widget in self.conteudo.winfo_children():
            widget.destroy()
        classe_tela(self.conteudo, self).pack(fill="both", expand=True)