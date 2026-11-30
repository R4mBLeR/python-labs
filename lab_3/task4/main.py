import numpy as np
import pandas as pd 
import plotly.express as px
df = pd.read_csv("dataset.csv")
df = df.drop(columns=['IMEI_number'])
df = df.drop_duplicates()
numeric_df = df.select_dtypes(include=[np.number])
corr_matrix = numeric_df.corr()
# print("Матрица корреляции: ", corr_matrix)

# print('Информация о данных')
# print(df.info())

df['price_at_GB'] = df['current_price(LKR)']/df['storage']
# df.head()

summary = df.groupby('Model')['current_price(LKR)'].agg(['count', 'mean', 'median']).reset_index()
summary.columns = ['Model', 'Count', 'Mean price', 'Median price']
# print("\nСводная таблица:", summary)

fig1 = px.bar(
    summary, 
    x='Model', 
    y='Mean price',
    text_auto='.3s',         
    title='Средняя цена по моделям',
    labels={'Model': 'Модель телефона', 'Mean price': 'Средняя цена (LKR)'},
)
fig1.show()

fig2 = px.box(
    df, 
    x='Model', 
    y='current_price(LKR)',
    color='Model',            
    title='Разброс цен и медиана по моделям',
    labels={'Model': 'Модель телефона', 'current_price(LKR)': 'Цена (LKR)'},
)
fig2.show()

trend_data = df.groupby('Months_since_release')['current_price(LKR)'].mean().reset_index()

fig3 = px.line(
    trend_data, 
    x='Months_since_release', 
    y='current_price(LKR)',
    title='Изменение цены в зависимости от даты релиза',
    labels={'Months_since_release': 'Месяцев с момента выхода', 'current_price(LKR)': 'Средняя цена (LKR)'},
)
fig3.show()

fig4 = px.scatter(
    df, 
    y='battery_health', 
    x='Months_since_release', 
    trendline='ols',          
    title='Здоровье батареи и дата с выхода',
    labels={'battery_health': 'Состояние батареи батареи ', 'Months_since_release': 'Месяцкв с выхода'},
)
fig4.show()

fig5 = px.imshow(
    corr_matrix, 
    text_auto='.2f',          
    title='Тепловая карта корреляции числовых признаков',
    template='plotly_white'
)
fig5.show()

filtered_df = df[df['battery_health']>=90]
top_5_expensive = filtered_df.nlargest(5, 'current_price(LKR)')[['Model', 'current_price(LKR)', 'battery_health', 'storage', 'display_replacement', 'screen_damages']]
print(top_5_expensive)