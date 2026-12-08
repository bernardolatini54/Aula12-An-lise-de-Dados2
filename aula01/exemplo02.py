import pandas as pd
# pip install openpyxl para arquivos do exel

df_vendas = pd.read_excel('./aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

print('\nMaior faturamento total: ')
# print(df_vendas['Faturamento Total (R$)'])
print(df_vendas['Faturamento Total (R$)'].max())

print('\nMenor faturamento total: ')
print(df_vendas['Faturamento Total (R$)'].min())

print('\nMédia do faturamento total: ')
print(df_vendas['Faturamento Total (R$)'].mean())

print('\nTotal geral: ')
print(df_vendas['Faturamento Total (R$)'].sum())

print('\nProdutos com faturamento acima da média: ')
