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
col_compartilhou_noticia_falsa = "Você já compartilhou uma notícia que descobriu ser falsa posteriormente?"
col_verifica_veracidade = "Você verifica a veracidade das notícias antes de compartilhar?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_compartilhou_noticia_falsa], df[col_verifica_veracidade])

# Exibir a tabela cruzada
print(crosstab_df)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Definir uma paleta de cores personalizadas
colors = sns.color_palette("husl", len(crosstab_df.columns))  # Utiliza a paleta "husl" do seaborn

# Criar o gráfico com cores personalizadas
crosstab_df.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors)

# Adicionar título e rótulos
plt.title('Compartilhamento de notícias falsas vs Verificação de veracidade', fontsize=16)
plt.xlabel('Compartilhou notícia falsa', fontsize=12)
plt.ylabel('Contagem', fontsize=12)
plt.xticks(rotation=0)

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
col_compartilhou_noticia_falsa = "Você já compartilhou uma notícia que descobriu ser falsa posteriormente?"
col_verifica_veracidade = "Você verifica a veracidade das notícias antes de compartilhar?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_compartilhou_noticia_falsa], df[col_verifica_veracidade])

# Calcular a porcentagem
crosstab_percentage = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Exibir a tabela cruzada
print(crosstab_percentage)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Definir uma paleta de cores personalizadas
colors = sns.color_palette("husl", len(crosstab_df.columns))  # Utiliza a paleta "husl" do seaborn

# Criar o gráfico com cores personalizadas
bars = crosstab_percentage.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors)

# Adicionar título e rótulos
plt.title('Porcentagem de Compartilhamento de notícias falsas vs Verificação de veracidade', fontsize=16)
plt.xlabel('Compartilhou notícia falsa', fontsize=12)
plt.ylabel('Porcentagem (%)', fontsize=12)
plt.xticks(rotation=0)

# Adicionar as porcentagens acima de cada coluna
for p in bars.patches:
    bars.annotate(f'{p.get_height():.1f}%', 
                  (p.get_x() + p.get_width() / 2., p.get_height()), 
                  ha='center', va='bottom')

# Ajustar o layout para evitar cortes e sobreposição
plt.tight_layout()

# Exibir o gráfico
plt.show()
