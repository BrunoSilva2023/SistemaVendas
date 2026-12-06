from datetime import datetime

def data_para_banco(texto):
    try:
        data = datetime.strptime(texto.strip(), "%d/%m/%Y")
    except ValueError:
        raise ValueError("Formato de data inválido. Use DD/MM/AAAA.")
    return data.strftime("%Y-%m-%d")

def data_para_tela(texto):
    if not texto:
        return ""
    try:
        data = datetime.strptime(texto.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Formato de data inválido. Use AAAA-MM-DD.")
    return data.strftime("%d/%m/%Y")