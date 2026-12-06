import customtkinter as ctk


janela = ctk.CTk()
janela.title("Sistema de vendas")
janela.geometry("1024x700")
janela.resizable(False, False)


titulo = ctk.CTkLabel(janela, text="Bem-vindo(a) ao Sistema de Vendas",font=ctk.CTkFont(size=25, weight="bold"))
titulo.pack(pady=(200, 30))

campo_usuario = ctk.CTkEntry(janela, placeholder_text="Digite o usuário", width=300)
campo_usuario.pack(pady=10)

campo_senha = ctk.CTkEntry(janela, placeholder_text="Digite a senha", width=300, show="*")
campo_senha.pack(pady=10)


botao_entrar = ctk.CTkButton(janela, text="ENTRAR", width=300)
botao_entrar.pack(pady=20)



janela.mainloop()