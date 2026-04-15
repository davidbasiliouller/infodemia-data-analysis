import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Criar um DataFrame a partir dos dados
data = {
    'Frequência': ['Frequentemente', 'Nunca', 'Raramente', 'Sempre', 'Às vezes'],
    'Facebook': [0, 0, 0, 0, 1],
    'Facebook, Instagram': [1, 0, 0, 1, 0],
    'Facebook, Instagram, Kwai, WhatsApp': [2, 0, 0, 0, 0],
    'Facebook, Instagram, TikTok': [1, 0, 0, 0, 0],
    'Facebook, Instagram, TikTok, Kwai, WhatsApp': [1, 0, 0, 0, 0],
    'Facebook, Instagram, TikTok, WhatsApp': [10, 0, 1, 1, 5],
    'Facebook, Instagram, TikTok, WhatsApp, Telegram': [1, 0, 0, 2, 0],
    'Facebook, Instagram, WhatsApp': [21, 0, 1, 3, 21],
    'Facebook, TikTok, WhatsApp': [1, 0, 0, 0, 0],
    'Facebook, WhatsApp': [4, 0, 0, 0, 3],
    'Instagram': [0, 0, 0, 0, 4],
    'Instagram, TikTok, WhatsApp': [14, 0, 1, 2, 5],
    'Instagram, TikTok, WhatsApp, Telegram': [2, 0, 0, 0, 0],
    'Instagram, WhatsApp': [17, 2, 3, 3, 14],
    'Instagram, WhatsApp, Telegram': [2, 0, 0, 0, 0],
    'Kwai, WhatsApp': [0, 0, 0, 0, 1],
    'TikTok': [1, 0, 0, 0, 0],
    'TikTok, WhatsApp': [2, 0, 0, 0, 0],
    'WhatsApp': [4, 1, 0, 2, 9]
}

df = pd.DataFrame(data)

# Transformar o DataFrame para melhor visualização
df.set_index('Frequência', inplace=True)

# Calcular porcentagens
percentage_df = df.div(df.sum(axis=1), axis=0) * 100

# Plotar os dados
plt.figure(figsize=(18, 10))  # Aumentar o tamanho da figura
percentage_df.plot(kind='bar', stacked=True, colormap='Set2')
plt.title('Frequência de Encontro de Notícias Duvidosas por Redes Sociais (%)', fontsize=16)
plt.xlabel('Frequência de Notícias Duvidosas', fontsize=12)
plt.ylabel('Porcentagem (%)', fontsize=12)
plt.xticks(rotation=45)
plt.ylim(0, 100)  # Definir limite do eixo Y de 0 a 100
plt.legend(title='Redes Sociais', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
