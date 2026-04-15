import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar o arquivo Excel
df = pd.read_csv('../../data/survey_responses.csv')

# Remover espaços a mais nas colunas
df.columns = df.columns.str.strip()

# Verificar os nomes das colunas
print(df.columns)

# Selecionar as colunas de interesse
col_faixa_etaria = "Qual sua faixa etária?"
col_conteudo = "Que tipo de conteúdo você costuma compartilhar em suas redes sociais?"

# Filtrar as linhas onde o conteúdo compartilhado inclui "Conteúdo político"
df_politico = df[df[col_conteudo].str.contains("Conteúdo político", case=False, na=False)]

# Verificar se o filtro funcionou corretamente
print(df_politico.head())

# Contagem de faixas etárias para conteúdos políticos
df_faixa_etaria = df_politico[col_faixa_etaria].value_counts().sort_index()

# Plotar o gráfico de barras
plt.figure(figsize=(8, 6))
sns.barplot(x=df_faixa_etaria.index, y=df_faixa_etaria.values, palette="Blues_d")

# Adicionar título e rótulos
plt.title('Distribuição de Faixas Etárias que Compartilham Conteúdo Político')
plt.ylabel('Frequência')
plt.xlabel('Faixa Etária')

# Exibir o gráfico
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
