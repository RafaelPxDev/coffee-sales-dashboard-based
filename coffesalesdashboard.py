#Criando ambiente

import pandas as pd

# Adicionar gráficos

import seaborn as sns
import matplotlib.pyplot as plt

# Ler o dataset

df = pd.read_csv('data/Coffesalesgit.csv')

# Exibir dados
print(df.columns)
#print(df.head(10))

# Explorar o dataset (EDA)

#df.head()
#df.info()
#df.describe()

# Criar KPIs

Faturamento = df['money'].sum()

# Grafico

#sns.barplot(x='produto', y='valor_total', data=df) 
#plt.show()