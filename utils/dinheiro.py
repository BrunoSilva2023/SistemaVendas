def reais_para_centavos (texto):
    texto = texto.strip().replace(",", ".")
    try:
        valor = float(texto)
    except ValueError:
        raise ValueError("Preço inválido: Use números, como 4,50.")
    return round(valor * 100)


def centavos_para_reais(centavos):
    return f"R$ {centavos / 100:.2f}".replace(".", ",")