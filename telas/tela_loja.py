import customtkinter as ctk
from servicos.loja_servico import cadastrar_loja

class TelaLoja(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#1D1461")
        titulo = ctk.CTkLabel(self, text="Cadastro da Loja",
                              font=ctk.CTkFont(size=22, weight="bold"))
        titulo.pack(pady=(30,20))


        linha1 = ctk.CTkFrame(self, fg_color="transparent")
        linha1.pack(pady=30, padx=30, anchor="w")

        self.campo_nome = ctk.CTkEntry(
            linha1, placeholder_text="Nome da Loja",
            width=300, 
            height=30, 
            font=ctk.CTkFont(size=16))        
        self.campo_nome.pack(side="left", padx=30)

        self.campo_cnpj = ctk.CTkEntry(linha1, placeholder_text="CNPJ",
        width=160,
        height=30,
        font=ctk.CTkFont(size=16))
        self.campo_cnpj.pack(side="left", padx=30)

        linha2 = ctk.CTkFrame(self, fg_color="transparent")
        linha2.pack(pady=30, padx=30, anchor="w")

        self.campo_cep = ctk.CTkEntry(linha2, placeholder_text="CEP", 
        width=160,
        height=30,
        font=ctk.CTkFont(size=16))
        self.campo_cep.pack(side="left", padx=30)

        self.campo_endereco = ctk.CTkEntry(linha2, placeholder_text="Endereço",
        width=300,
        height=30,
        font=ctk.CTkFont(size=16))
        self.campo_endereco.pack(side="left", padx=30)

        self.campo_numero = ctk.CTkEntry(linha2, placeholder_text="Número",
        width=100,
        height=30,
        font=ctk.CTkFont(size=16))
        self.campo_numero.pack(side="left", padx=30)

        linha3 = ctk.CTkFrame(self, fg_color="transparent")
        linha3.pack(pady=30, padx=30, anchor="w")

        self.campo_ddd = ctk.CTkEntry(linha3, placeholder_text="DDD",
        width=80,
        height=30,
        font=ctk.CTkFont(size=16)
        )
        self.campo_ddd.pack(side="left", padx=30)        

        self.campo_telefone = ctk.CTkEntry(linha3, placeholder_text="Telefone",
        width=160,
        height=30,
        font=ctk.CTkFont(size=16)
        )
        self.campo_telefone.pack(side="left", pady=10, padx=30)

        self.botao_salvar = ctk.CTkButton(self, text="Cadastrar", width=160,
         height=40, font=ctk.CTkFont(size=16), command=self.salvar)
        self.botao_salvar.pack(pady=(10, 5), padx=30, anchor="w")

        self.mensagem = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=16))
        self.mensagem.pack(padx=30, anchor="w")

    def salvar(self):
        try:
            cadastrar_loja(
                self.campo_nome.get(),
                self.campo_cnpj.get(),
                self.campo_cep.get(),
                self.campo_endereco.get(),
                self.campo_numero.get(),
                self.campo_ddd.get(),
                self.campo_telefone.get()
            )
        except ValueError as erro:
            self.mensagem.configure(text=str(erro), text_color="red")
        else:
            self.mensagem.configure(text="Loja cadastrada com sucesso!", text_color="green")
            self.limpar_campos()
            
    def limpar_campos(self):
        self.campo_nome.delete(0, "end")
        self.campo_cnpj.delete(0, "end")
        self.campo_cep.delete(0, "end")
        self.campo_endereco.delete(0, "end")
        self.campo_numero.delete(0, "end")
        self.campo_ddd.delete(0, "end")
        self.campo_telefone.delete(0, "end")