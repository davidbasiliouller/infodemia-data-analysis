'''
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar o arquivo Excel
df = pd.read_csv('../../data/survey_responses.csv')

# Remover espaços a mais nas colunas
df.columns = df.columns.str.strip()

# Exibir as colunas disponíveis
print(df.columns)

# Selecionar as colunas de interesse
col_faixa_etaria = "Qual sua faixa etária?"
col_frequencia_redes = "Com que frequência você utiliza redes sociais?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_faixa_etaria], df[col_frequencia_redes])

# Exibir a tabela cruzada
print(crosstab_df)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Definir cores personalizadas para as barras
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']

# Criar o gráfico com cores personalizadas
crosstab_df.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors)

# Adicionar título e rótulos
plt.title('Frequência de uso das redes sociais por faixa etária', fontsize=16)
plt.xlabel('Faixa Etária', fontsize=12)
plt.ylabel('Contagem', fontsize=12)
plt.xticks(rotation=45)

# Ajustar o layout para evitar cortes e sobreposição
plt.tight_layout()

# Exibir o gráfico
plt.show()
'''
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar o arquivo Excel
df = pd.read_csv('../../data/survey_responses.csv')

# Remover espaços a mais nas colunas
df.columns = df.columns.str.strip()

# Exibir as colunas disponíveis
print(df.columns)

# Selecionar as colunas de interesse
col_faixa_etaria = "Qual sua faixa etária?"
col_frequencia_redes = "Com que frequência você utiliza redes sociais?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_faixa_etaria], df[col_frequencia_redes])

# Calcular a porcentagem em relação ao total para cada faixa etária
crosstab_percent = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Exibir a tabela de porcentagens
print(crosstab_percent)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Definir cores personalizadas para as barras
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']

# Criar o gráfico com cores personalizadas
crosstab_percent.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors)

# Adicionar título e rótulos
plt.title('Frequência de uso das redes sociais por faixa etária (em porcentagem)', fontsize=16)
plt.xlabel('Faixa Etária', fontsize=12)
plt.ylabel('Porcentagem (%)', fontsize=12)
plt.xticks(rotation=45)

# Ajustar o layout para evitar cortes e sobreposição
plt.tight_layout()

# Exibir o gráfico
plt.show()



