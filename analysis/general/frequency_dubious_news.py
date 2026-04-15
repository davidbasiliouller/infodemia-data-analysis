

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar os dados
df = pd.read_csv(r'../../data/survey_responses.csv')

# Remover espaços a mais nas colunas
df.columns = df.columns.str.strip()

# Calcular a contagem de participantes por faixa etária
counts = df['Com que frequência você encontra notícias que parecem duvidosas ou falsas?'].value_counts()
total_participants = counts.sum()

# Calcular porcentagens
percentages = (counts / total_participants) * 100

# Criar gráfico
fig, ax = plt.subplots(figsize=(10, 6))  # Ajustar o tamanho da figura
sns.barplot(x=percentages.index, y=percentages.values, ax=ax, palette='Set2')

# Configurar o título e rótulos
plt.title('Distribuição da frequência de notícias que parecem duvidosas ou falsas(%)', fontsize=12)
ax.set_ylabel('Porcentagem (%) de participantes', fontsize=12)
ax.set_xlabel('Frequência de encontro de notícias que parecem duvidosas ou falsas', fontsize=12)
plt.ylim(0, 100)  # Definir limite do eixo Y de 0 a 100

# Adicionar porcentagens acima das barras
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha='center', va='bottom', fontsize=10)

# Exibir o gráfico
plt.tight_layout()
plt.show()

