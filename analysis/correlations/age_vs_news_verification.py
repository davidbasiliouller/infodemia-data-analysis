##Faixa etária vs. verificação de veracidade das notícias
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar os dados
df = pd.read_csv(r'../../data/survey_responses.csv')

# Remover espaços a mais nas colunas
df.columns = df.columns.str.strip()

# Selecionar as colunas de interesse
col_idade = "Qual sua faixa etária?"
col_verifica_veracidade = "Você verifica a veracidade das notícias antes de compartilhar?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_idade], df[col_verifica_veracidade])

# Calcular porcentagens
percentage_df = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Usar uma paleta de cores personalizada
colors = sns.color_palette("Set2", len(percentage_df.columns))  # Mudando para uma paleta com cores distintas

# Criar o gráfico com porcentagens
ax = percentage_df.plot(kind='bar', stacked=False, figsize=(15, 8), color=colors, width=0.9)

# Adicionar título e rótulos
plt.title('Porcentagem de Verificação da Veracidade das Notícias por Faixa Etária', fontsize=14)
plt.xlabel('Faixa etária', fontsize=12)
plt.ylabel('Porcentagem (%)', fontsize=12)

# Adicionar porcentagens em cima das barras
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha='center', va='bottom',
                fontsize=6)  # Defina o tamanho da fonte aqui

    
# Ajustar o layout para evitar corte dos rótulos
plt.tight_layout()

# Rotacionar os rótulos do eixo X para melhor visualização
plt.xticks(rotation=0, ha='right')

# Adicionando a legenda
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.2), ncol=3)

# Exibir o gráfico
plt.show()
