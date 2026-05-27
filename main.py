# funções de conversão

def real_dolar(real):
    dolar = real / 5.20
    return dolar

def real_euro(real):
    euro = real / 5.70
    return euro

def real_libra(real):
    libra = real / 6.60
    return libra


# entrada de dados
valor = float(input("Digite um valor em R$: "))

# saída de dados
print("Valor em Dólar: US$ {:.2f}".format(real_dolar(valor)))
print("Valor em Euro: € {:.2f}".format(real_euro(valor)))
print("Valor em Libra: £ {:.2f}".format(real_libra(valor)))