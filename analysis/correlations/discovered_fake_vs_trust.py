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
col_reacao_noticia_falsa = "Qual foi a sua reação ao descobrir que a notícia era falsa?"
col_confianca_noticias = "Como você classifica a sua confiança em notícias encontradas em redes sociais?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_reacao_noticia_falsa], df[col_confianca_noticias])

# Exibir a tabela cruzada
print(crosstab_df)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Definir cores personalizadas para as barras
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']  # Exemplo de cores

# Criar o gráfico com cores personalizadas
crosstab_df.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors)

# Adicionar título e rótulos
plt.title('Reação ao descobrir notícias falsas vs Confiança em notícias em redes sociais', fontsize=16)
plt.xlabel('Reação ao descobrir notícia falsa', fontsize=12)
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
col_reacao_noticia_falsa = "Qual foi a sua reação ao descobrir que a notícia era falsa?"
col_confianca_noticias = "Como você classifica a sua confiança em notícias encontradas em redes sociais?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_reacao_noticia_falsa], df[col_confianca_noticias])

# Calcular porcentagens
percentage_df = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Exibir a tabela de porcentagens
print(percentage_df)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Definir cores personalizadas para as barras
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']  # Exemplo de cores

# Criar o gráfico com porcentagens
ax = percentage_df.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors)

# Adicionar título e rótulos
plt.title('Reação ao descobrir notícias falsas vs Confiança em notícias em redes sociais', fontsize=16)
plt.xlabel('Reação ao descobrir notícia falsa', fontsize=12)
plt.ylabel('Porcentagem (%)', fontsize=12)
plt.xticks(rotation=45)

# Adicionar porcentagens em cima das barras
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha='center', va='bottom')

# Ajustar o layout para evitar cortes e sobreposição
plt.tight_layout()

# Exibir o gráfico
plt.show()

