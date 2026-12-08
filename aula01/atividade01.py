import pandas as pd

estoque = [
    25, 48, 12, 35, 60,
    18, 42, 15, 75, 30,
    55, 20, 90, 10, 38,
    65, 45, 28, 80, 50,
    32, 70, 15, 95, 40,
    22, 58, 50, 100, 18,
    45, 62, 25, 85, 30,
    55, 12, 75, 42, 68,
    20, 90, 35, 48, 110,
    15, 52, 28, 72, 40
]

serie_estoque = pd.Series(estoque)

print('\nO estoque:')
print(serie_estoque)

print('\nO estoque do produto 8 é de:')
print(serie_estoque[7])

print('\nAs quantidades de produtos do indice 20 até 0 30:')
print(serie_estoque[20:31])

print('\nOs produtos nas posições 3, 7 e 15:')
print(serie_estoque[[3, 7, 15]])

print('\nAdicionar 10 unidades ao estoque:')
print(serie_estoque + 10)

print('\nRetirada de 5 unidades:')
print(serie_estoque + 10 - 5)

print('\nProdutos com estoque superior a 50 unidades:')
print(serie_estoque[serie_estoque > 50])

print('\nApenas produtos com 30 unidades:')
print(serie_estoque[serie_estoque == 30])