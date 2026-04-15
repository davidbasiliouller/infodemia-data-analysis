import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar os dados
df = pd.read_csv('../../data/survey_responses.csv')

# Remover espaços a mais nas colunas
df.columns = df.columns.str.strip()

# Imprimir as colunas
print("Colunas do DataFrame:")
print(df.columns)

# Verificar estatísticas básicas dos dados
print("Estatísticas básicas:")
print(df.describe())

# Filtrar apenas as faixas etárias desejadas
faixas_desejadas = ["Menos de 18 anos", "18-24 anos"]
df_jovens = df[df['Qual sua faixa etária?'].isin(faixas_desejadas)]

# Filtrar aqueles que verificam a veracidade "Às vezes" ou "Raramente"
verificacao_desejada = ["Às vezes", "Raramente"]
df_filtrado = df_jovens[df_jovens['Você verifica a veracidade das notícias antes de compartilhar?'].isin(verificacao_desejada)]

# Verifique se o DataFrame filtrado não está vazio
if df_filtrado.empty:
    print("Nenhum perfil jovem encontrado com as condições especificadas.")
else:
    # Contar a frequência de compartilhamento de notícias
    frequencia_compartilhamento = df_filtrado['Com qual frequência você compartilha/divulga notícias nas redes sociais?'].value_counts().reset_index()
    frequencia_compartilhamento.columns = ['Frequência de Compartilhamento', 'Contagem']

    # Calcular a porcentagem
    total_perfis = frequencia_compartilhamento['Contagem'].sum()
    frequencia_compartilhamento['Porcentagem'] = (frequencia_compartilhamento['Contagem'] / total_perfis) * 100

    # Plotar os resultados
    plt.figure(figsize=(10, 6))
    sns.barplot(data=frequencia_compartilhamento, 
                x='Frequência de Compartilhamento', 
                y='Porcentagem', 
                palette='viridis')
    
    # Adicionar rótulos de porcentagem acima das barras
    for index, row in frequencia_compartilhamento.iterrows():
        plt.text(index, row['Porcentagem'] + 1, f"{row['Porcentagem']:.1f}%", color='black', ha='center')

    plt.title('Frequência de Compartilhamento de Notícias por Perfis Jovens que Verificam Raramente ou Às Vezes')
    plt.xlabel('Frequência de Compartilhamento')
    plt.ylabel('Porcentagem (%)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
