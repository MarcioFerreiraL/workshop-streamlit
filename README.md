# 🚗 Dashboard de Acidentes de Trânsito com Streamlit

Este projeto é um dashboard interativo para visualização de dados de acidentes de trânsito, desenvolvido com a biblioteca Streamlit em Python.

Os dados utilizados (`datatran2025.csv`) permitem a análise e filtragem de ocorrências, fornecendo insights visuais sobre os acidentes.

## ✨ Funcionalidades

O dashboard permite ao usuário:

* Visualizar o número total de acidentes com base nos filtros aplicados.
* Filtrar os acidentes por **Estado (UF)**.
* Filtrar os acidentes por **Tipo de Acidente**.
* Ver um **mapa interativo** com a geolocalização de cada ocorrência.
* Analisar gráficos de barras com o total de acidentes por UF.
* Visualizar um gráfico de linhas da evolução de acidentes ao longo do tempo.
* Verificar a tabela de dados brutos.

## 🛠️ Tecnologias Utilizadas

* **Python**
* **Streamlit:** Para a criação do web app e da interface interativa.
* **Pandas:** Para manipulação e filtragem dos dados.
* **Plotly Express:** (Implicitamente usado pelo Streamlit para alguns gráficos)

## 🚀 Como Executar o Projeto

1.  **Clone o repositório:**
    ```bash
    git clone [URL-DO-SEU-REPOSITORIO]
    cd [NOME-DO-REPOSITORIO]
    ```

2.  **Instale as dependências:**
    (É recomendado criar um ambiente virtual)
    ```bash
    pip install streamlit pandas
    ```

3.  **Execute a aplicação Streamlit:**
    ```bash
    streamlit run main.py
    ```

4.  Abra o seu navegador no endereço local fornecido (geralmente `http://localhost:8501`).
