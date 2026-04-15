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
col_escolaridade = "Escolaridade?"
col_verifica_veracidade = "Você verifica a veracidade das notícias antes de compartilhar?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_escolaridade], df[col_verifica_veracidade])

# Exibir a tabela cruzada para verificação
print(crosstab_df)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Usar uma paleta de cores personalizada
colors = sns.color_palette("husl", len(crosstab_df.columns))

# Criar o gráfico de barras com cores personalizadas
ax = crosstab_df.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors, width=0.7)

# Adicionar título e rótulos
plt.title('Verificação da veracidade das notícias por escolaridade', fontsize=14)
plt.xlabel('Escolaridade', fontsize=12)
plt.ylabel('Contagem', fontsize=12)
plt.xticks(rotation=45, ha='right')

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
col_escolaridade = "Escolaridade?"
col_verifica_veracidade = "Você verifica a veracidade das notícias antes de compartilhar?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_escolaridade], df[col_verifica_veracidade])

# Calcular a porcentagem em relação ao total para cada faixa de escolaridade
crosstab_percent = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Exibir a tabela de porcentagens para verificação
print(crosstab_percent)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Usar uma paleta de cores personalizada
colors = sns.color_palette("husl", len(crosstab_percent.columns))

# Criar o gráfico de barras com cores personalizadas
ax = crosstab_percent.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors, width=0.7)

# Adicionar título e rótulos
plt.title('Verificação da veracidade das notícias por escolaridade (em porcentagem)', fontsize=14)
plt.xlabel('Escolaridade', fontsize=12)
plt.ylabel('Porcentagem (%)', fontsize=12)
plt.xticks(rotation=45, ha='right')

# Ajustar o layout para evitar cortes e sobreposição
plt.tight_layout()

# Exibir o gráfico
plt.show()

