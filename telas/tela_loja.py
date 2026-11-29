import customtkinter as ctk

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

