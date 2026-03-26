# 🚗 Análise de Dados de Veículos

> Aplicativo web interativo para visualização e análise de dados de anúncios de venda de carros, desenvolvido com Python e Streamlit.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![Status](https://img.shields.io/badge/status-online-brightgreen)

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Estrutura de Arquivos](#-estrutura-de-arquivos)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Como Funciona — app.py](#-como-funciona--apppy)
- [Como Funciona — requirements.txt](#-como-funciona--requirementstxt)
- [Como Rodar Localmente](#-como-rodar-localmente)
- [Aplicativo Online](#-aplicativo-online)
- [Melhorias Realizadas](#-melhorias-realizadas)
- [Contato](#-contato)

---

## 📖 Sobre o Projeto

Este é um **aplicativo web de análise de dados** criado com [Streamlit](https://streamlit.io/), uma biblioteca Python que transforma scripts em apps web interativos sem precisar saber HTML, CSS ou JavaScript.

O app carrega um arquivo CSV com dados de anúncios de venda de veículos e permite ao usuário explorar esses dados visualmente através de gráficos interativos e métricas resumidas.

🌐 **Acesse o app online:** [analise-de-dados-de-veiculos.onrender.com](https://analise-de-dados-de-veiculos.onrender.com/)

---

## ✨ Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 📊 Métricas gerais | Total de veículos, preço médio e quilometragem média |
| 📈 Histograma | Distribuição da quilometragem de todos os veículos |
| 🔵 Gráfico de dispersão | Relação entre quilometragem e preço |
| 🗃️ Tabela de dados | Visualização completa dos dados brutos do CSV |
| ❌ Tratamento de erros | Mensagem amigável se o arquivo CSV não for encontrado |
| 📱 Layout responsivo | Interface em colunas que se adapta ao tamanho da tela |

---

## 📁 Estrutura de Arquivos

```
/
├── app.py             → Código principal do aplicativo Streamlit
├── vehicles.csv       → Base de dados com os anúncios de veículos
├── requirements.txt   → Lista de bibliotecas Python necessárias
├── notebooks/         → Pasta com notebooks de análise exploratória
└── README.md          → Documentação do projeto
```

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Para que serve |
|---|---|
| **Python** | Linguagem de programação principal |
| **Streamlit** | Transforma o script Python em um app web interativo |
| **Pandas** | Lê e manipula os dados do arquivo CSV |
| **Plotly** | Gera gráficos interativos (histograma e dispersão) |

---

## ⚙️ Como Funciona — `app.py`

O arquivo `app.py` é o coração do projeto. Veja o que cada parte faz:

### Configuração da página

```python
st.set_page_config(
    page_title="Análise de Veículos",
    page_icon="🚗",
    layout="wide"
)
```
Define o título que aparece na aba do navegador, o ícone da página e o layout como `wide` (largura total da tela, sem margens laterais).

---

### Leitura dos dados com tratamento de erro

```python
try:
    car_data = pd.read_csv('vehicles.csv')
except FileNotFoundError:
    st.error("❌ Arquivo 'vehicles.csv' não encontrado.")
    st.stop()
```
- `pd.read_csv()` → lê o arquivo CSV e transforma em uma tabela (DataFrame) que o Python consegue manipular
- O bloco `try/except` **evita que o app quebre** caso o arquivo não exista — em vez disso, exibe uma mensagem de erro amigável e para a execução com `st.stop()`

---

### Métricas gerais

```python
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total de Veículos", f"{len(car_data):,}")
```
- `st.columns(3)` → divide a tela em 3 colunas lado a lado
- `st.metric()` → exibe um número em destaque com título
- `len(car_data)` → conta quantas linhas (veículos) existem no CSV
- `f"{valor:,}"` → formata o número com separador de milhar (ex: `1,234`)

---

### Histograma

```python
fig_hist = px.histogram(
    car_data,
    x="odometer",
    title="Distribuição de Quilometragem",
    labels={"odometer": "Quilometragem (km)"},
    color_discrete_sequence=["#7700ff"]
)
st.plotly_chart(fig_hist, use_container_width=True)
```
- `px.histogram()` → cria um histograma usando a coluna `odometer` do CSV
- Um histograma agrupa os valores em faixas e mostra **quantos veículos caem em cada faixa de quilometragem**
- `color_discrete_sequence` → define a cor das barras
- `st.plotly_chart()` → renderiza o gráfico interativo na tela do app

---

### Gráfico de dispersão

```python
fig_scatter = px.scatter(
    car_data,
    x="odometer",
    y="price",
    title="Quilometragem vs. Preço",
    opacity=0.5
)
st.plotly_chart(fig_scatter, use_container_width=True)
```
- `px.scatter()` → cria um gráfico de dispersão (cada ponto = um veículo)
- O eixo X é a quilometragem e o eixo Y é o preço — isso permite ver se **carros com mais km custam menos**
- `opacity=0.5` → deixa os pontos semitransparentes para visualizar melhor onde há muitos pontos sobrepostos

---

### Checkboxes ao invés de botões

```python
if st.checkbox("📊 Mostrar Histograma"):
    # exibe o gráfico
```
O app usa `st.checkbox()` em vez de `st.button()`. A diferença é importante: com botões, clicar em um apagava o outro gráfico. Com checkboxes, **ambos podem ficar visíveis ao mesmo tempo**.

---

### Tabela de dados brutos

```python
if st.checkbox("🗃️ Mostrar tabela de dados brutos"):
    st.dataframe(car_data, use_container_width=True)
```
`st.dataframe()` exibe a tabela completa do CSV de forma interativa — o usuário pode rolar, ordenar por coluna e pesquisar os dados diretamente na tela.

---

## 📦 Como Funciona — `requirements.txt`

```
pandas
plotly
streamlit
```

Este arquivo lista todas as **bibliotecas externas** que o projeto precisa para funcionar. Quando você rodar `pip install -r requirements.txt`, o Python instala todas de uma vez automaticamente.

> ⚠️ No código original, estava escrito `plotly_express` — isso estava errado e causaria erro na instalação. O nome correto do pacote é `plotly` (que já inclui o `plotly.express` dentro dele).

---

## 🚀 Como Rodar Localmente

### Pré-requisitos
- Python 3.8 ou superior instalado
- pip (gerenciador de pacotes do Python)

### Passo a passo

**1. Clone o repositório:**
```bash
git clone https://github.com/THMattos/my-new-repo.git
cd my-new-repo
```

**2. Instale as dependências:**
```bash
pip install -r requirements.txt
```

**3. Execute o aplicativo:**
```bash
streamlit run app.py
```

**4. Acesse no navegador:**
```
http://localhost:8501
```

O Streamlit abrirá o app automaticamente no navegador. Qualquer alteração salva no `app.py` atualiza o app em tempo real!

---

## 🌐 Aplicativo Online

O app está publicado e acessível publicamente via Render:

🔗 **[analise-de-dados-de-veiculos.onrender.com](https://analise-de-dados-de-veiculos.onrender.com/)**

> O Render é uma plataforma de hospedagem gratuita para apps Python. O `requirements.txt` é usado por ele para instalar as dependências automaticamente no servidor.

---

## 🔧 Melhorias Realizadas

Estas melhorias foram feitas em relação ao código original:

| Arquivo | Problema original | Correção |
|---|---|---|
| `requirements.txt` | `plotly_express` — nome de pacote inválido | Corrigido para `plotly` |
| `app.py` | Dois `st.button()` conflitavam entre si | Substituídos por `st.checkbox()` |
| `app.py` | Sem tratamento de erro para o CSV | Adicionado bloco `try/except` com `st.stop()` |
| `app.py` | Sem nenhuma estatística dos dados | Adicionadas métricas: total, preço médio e km médio |
| `app.py` | Layout em coluna única estreita | Layout `wide` com colunas lado a lado |
| `app.py` | Gráficos sem cores personalizadas | Cores adicionadas para melhor visualização |
| `app.py` | Sem tabela de dados brutos | Adicionada opção de visualizar o CSV completo |

---

## 📬 Contato

- 💼 [LinkedIn](https://www.linkedin.com/in/thiagodemattos-/)
- 🐱 [GitHub](https://github.com/THMattos)
- 📸 [Instagram](https://www.instagram.com/thmattosrj/)
- 📧 thiagodemattos25@gmail.com

---

<p align="center">Feito com ❤ por <strong>Thiago de Mattos</strong></p>
