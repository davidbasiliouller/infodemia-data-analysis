##Compartilhamento com grupos específicos vs. verificação de veracidade
##Frequência de uso de redes sociais vs. confiança nas notícias
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar os dados
df = pd.read_csv(r'../../data/survey_responses.csv')

# Remover espaços a mais nas colunas
df.columns = df.columns.str.strip()

# Selecionar as colunas de interesse
col_um = "Com quais grupos de pessoas você compartilha as noticias nas redes sociais?"
col_dois = "Você verifica a veracidade das notícias antes de compartilhar?"

# Criar uma tabela cruzada (crosstab) para contar a frequência de respostas
crosstab_df = pd.crosstab(df[col_um], df[col_dois])


# Calcular porcentagens
percentage_df = crosstab_df.div(crosstab_df.sum(axis=1), axis=0) * 100

# Usar uma paleta de cores personalizada
colors = sns.color_palette("Set2", len(percentage_df.columns))

# Criar o gráfico com porcentagens
ax = percentage_df.plot(kind='bar', stacked=False, figsize=(15, 8), color=colors, width=0.8)

# Adicionar título e rótulos
plt.title('Compartilhamento com grupos específicos vs. verificação de veracidade', fontsize=14)
plt.xlabel('Grupos que compartilha noticia ', fontsize=12)
plt.ylabel('Porcentagem (%) de verificação de veracidade', fontsize=12)

# Adicionar porcentagens em cima das barras
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha='center', va='bottom',
                fontsize=8)  # Tamanho da fonte ajustado

# Ajustar o layout para evitar corte dos rótulos
plt.tight_layout()

# Rotacionar os rótulos do eixo X para melhor visualização
plt.xticks(rotation=0, ha='center',fontsize=8)  

# Adicionando a legenda
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.158), ncol=3)  # Ajuste aqui se necessário

# Exibir o gráfico
plt.show()
