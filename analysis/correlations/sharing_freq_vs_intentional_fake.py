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
col_frequencia_compartilha = "Com qual frequência você compartilha/divulga notícias nas redes sociais?"
col_divulga_falsas = "Você divulga noticias falsas intencionalmente?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_frequencia_compartilha], df[col_divulga_falsas])

# Exibir a tabela cruzada
print(crosstab_df)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Definir cores personalizadas para as barras
colors = ['#1f77b4', '#ff7f0e']  # Exemplo de cores azul e laranja

# Criar o gráfico com cores personalizadas
crosstab_df.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors)

# Adicionar título e rótulos
plt.title('Frequência de compartilhamento de notícias vs Divulgação intencional de notícias falsas', fontsize=16)
plt.xlabel('Frequência de Compartilhamento', fontsize=12)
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
col_frequencia_compartilha = "Com qual frequência você compartilha/divulga notícias nas redes sociais?"
col_divulga_falsas = "Você divulga noticias falsas intencionalmente?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_frequencia_compartilha], df[col_divulga_falsas])

# Calcular porcentagens
percentage_df = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Exibir a tabela de porcentagens
print(percentage_df)

# Plotar um gráfico de barras agrupadas para visualizar a relação
plt.figure(figsize=(12, 6))

# Definir cores personalizadas para as barras
colors = ['#1f77b4', '#ff7f0e']  # Exemplo de cores azul e laranja

# Criar o gráfico com porcentagens
ax = percentage_df.plot(kind='bar', stacked=False, figsize=(12, 6), color=colors)

# Adicionar título e rótulos
plt.title('Frequência de compartilhamento de notícias vs Divulgação intencional de notícias falsas', fontsize=16)
plt.xlabel('Frequência de Compartilhamento', fontsize=12)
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
