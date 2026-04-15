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
col_fonte_informacao = "Qual é a sua principal fonte de informação?"
col_verifica_veracidade = "Você verifica a veracidade das notícias antes de compartilhar?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_fonte_informacao], df[col_verifica_veracidade])

# Calcular porcentagens
percentage_df = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Exibir a tabela de porcentagens
print(percentage_df)

# Plotar um gráfico de barras para visualizar a relação (colunas separadas)
plt.figure(figsize=(12, 6))

# Usar uma paleta de cores personalizada
colors = sns.color_palette("Set2", len(percentage_df.columns))  # Mudando para uma paleta com cores distintas

# Criar o gráfico com porcentagens
ax = percentage_df.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors, width=0.8)

# Adicionar título e rótulos
plt.title('Porcentagem de Verificação da Veracidade das Notícias por Principal Fonte de Informação', fontsize=14)
plt.xlabel('Principal Fonte de Informação', fontsize=12)
plt.ylabel('Porcentagem (%)', fontsize=12)

# Adicionar porcentagens em cima das barras
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha='center', va='bottom')

# Rotacionar os rótulos do eixo X para melhor visualização
plt.xticks(rotation=45, ha='right')

# Ajustar o layout para evitar corte dos rótulos
plt.tight_layout()

# Exibir o gráfico
plt.show()
