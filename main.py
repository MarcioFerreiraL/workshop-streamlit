import streamlit as st
import pandas as pd

st.title('Meu Primeiro App com Streamlit')
st.write("Testando dados da PRF no streamlit")

st.subheader('Tabela de Dados')
df = pd.read_csv(".\data\datatran2025.csv", encoding='cp1252', sep=';', decimal=',')

todas_as_colunas = df.columns.tolist()

colunas_selecionadas = st.multiselect(
    'Selecione as colunas que deseja ver:',
    options=todas_as_colunas,
    default=['municipio', 'causa_acidente', 'feridos', 'mortos']
)


if colunas_selecionadas:

    st.dataframe(df[colunas_selecionadas])

else:

    st.info("Por favor, selecione uma ou mais colunas acima.")

st.subheader('Mapa de Acidentes')

map_data = df[['latitude', 'longitude', 'feridos']].copy()
    
map_data.dropna(subset=['latitude', 'longitude'], inplace=True)
    
st.subheader("Mapa simples com tamanho proporcional aos feridos")
st.map(
        map_data,
        zoom=3,
        size='feridos' 
    )