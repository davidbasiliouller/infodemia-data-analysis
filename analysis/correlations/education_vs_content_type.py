import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar os dados
df = pd.read_csv(r'../../data/survey_responses.csv')

# Remover espaços a mais nas colunas
df.columns = df.columns.str.strip()

# Selecionar as colunas de interesse
col_escolaridade = "Escolaridade?"
col_tipo_conteudo = "Que tipo de conteúdo você costuma compartilhar em suas redes sociais?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_escolaridade], df[col_tipo_conteudo])

# Calcular porcentagens
percentage_df = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Usar uma paleta de cores personalizada
colors = sns.color_palette("Set2", len(percentage_df.columns))

# Criar o gráfico com porcentagens
fig, ax = plt.subplots(figsize=(16, 8))  # Aumentando o tamanho do gráfico para 16x8

# Plotar os dados
percentage_df.plot(kind='bar', stacked=False, ax=ax, color=colors, width=0.7)

# Adicionar título e rótulos
plt.title('Porcentagem de Conteúdo Compartilhado por Escolaridade', fontsize=16)
plt.xlabel('Escolaridade', fontsize=12)
plt.ylabel('Porcentagem (%)', fontsize=12)

# Adicionar porcentagens em cima das barras
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha='center', va='bottom', fontsize=8)

# Ajustar o layout para evitar corte dos rótulos
plt.tight_layout()

# Rotacionar mais os rótulos do eixo X para melhor visualização
plt.xticks(rotation=60, ha='right')

# Adicionando a legenda abaixo do gráfico
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.2), ncol=3, title="Tipo de Conteúdo Compartilhado")

# Exibir o gráfico
plt.show()
