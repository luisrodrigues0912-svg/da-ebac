
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# lendo os dados
df = pd.read_csv('gasolina.csv')

# criando o gráfico
plt.figure(figsize=(10,5))
sns.lineplot(x='dia', y='venda', data=df, marker='o')

# customizações
plt.title('Preço médio da gasolina em São Paulo')
plt.xlabel('Dia')
plt.ylabel('Preço de venda')
plt.grid(True)

# salvando imagem
plt.savefig('gasolina.png')
