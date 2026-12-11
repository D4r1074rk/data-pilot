# 📊 Data Pilot

O **Data Pilot** é um painel interativo de análise de vendas desenvolvido em Python. O projeto realiza a limpeza e o processamento de dados, apresenta indicadores de desempenho em um dashboard e permite consultar informações por meio de um assistente de IA que responde em português.

O objetivo é facilitar a análise dos dados de vendas, transformando informações de pedidos em indicadores claros e úteis para a tomada de decisões.

## 🚀 Funcionalidades

### Preparação e tratamento dos dados
- Leitura dos dados originais utilizando Pandas.
- Conversão e padronização das datas e dos status dos pedidos.
- Remoção de registros duplicados.
- Cálculo da receita de cada pedido.
- Exportação dos dados tratados para um novo arquivo CSV.

### Dashboard interativo
- Receita total das vendas concluídas.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Quantidade de clientes únicos.
- Taxa de cancelamento.
- Gráfico de faturamento mensal.
- Filtro por categoria de produto, que atualiza os indicadores e o gráfico.

### Assistente inteligente
- Chat em português integrado ao dashboard.
- Integração com modelos de IA por meio do OpenRouter.
- Uso de chamadas de ferramentas (*Function Calling*) para consultar os dados.
- Respostas baseadas em cálculos realizados pelo Python, evitando que a IA invente valores.

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem principal do projeto.
- **Pandas:** tratamento, organização e análise dos dados.
- **Streamlit:** desenvolvimento da interface interativa.
- **Plotly Express:** criação de gráficos interativos.
- **OpenRouter:** acesso ao modelo de inteligência artificial.
- **OpenAI Python SDK:** comunicação com a API e implementação de chamadas de ferramentas.
- **python-dotenv:** gerenciamento das variáveis de ambiente.

## 📁 Estrutura do projeto

```text
data-pilot-main/
│
├── data/
│   ├── sales.csv
│   └── sales_clean.csv
│
├── src/
│
├── app.py
├── main.py
├── chat.py
├── tools.py
├── teste_api.py
├── teste_chat.py
├── main.ipynb
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Como executar o projeto

### 1. Pré-requisitos

- Python 3.11 ou superior.
- Uma chave de API do [OpenRouter](https://openrouter.ai/).

### 2. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd data-pilot-main
```

### 3. Instalar as dependências

Recomenda-se criar um ambiente virtual:

```bash
python -m venv .venv
```

No Windows, ative o ambiente:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar a API

Crie uma cópia do arquivo `.env.example` com o nome `.env`.

No Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Abra o arquivo `.env` e insira sua chave do OpenRouter:

```env
OPENROUTER_API_KEY=sua_chave_aqui
```

**Importante:** não compartilhe sua chave de API nem envie o arquivo `.env` para o GitHub. Ele está incluído no `.gitignore`.

### 5. Preparar os dados

Caso o arquivo tratado ainda não exista, execute:

```bash
python main.py
```

Esse processo realiza a preparação dos dados e gera o arquivo `data/sales_clean.csv`.

### 6. Iniciar o dashboard

Execute:

```bash
python -m streamlit run app.py
```

O Streamlit abrirá o dashboard no navegador, normalmente no endereço:

```text
http://localhost:8501
```

## 📸 Demonstração do projeto

### Dashboard de vendas

![Dashboard Data Pilot](capturas_de_tela/dashboard.png)

### Assistente de IA

![Assistente de IA Data Pilot](capturas_de_tela/chat.png)


## 🤖 Ferramentas disponíveis para o assistente

O assistente utiliza funções Python para obter os indicadores diretamente dos dados tratados.

| Ferramenta | Descrição |
|---|---|
| `calcular_receita` | Calcula a receita total das vendas concluídas. |
| `contar_pedidos` | Conta os pedidos concluídos. |
| `calcular_ticket_medio` | Calcula o valor médio por pedido concluído. |
| `contar_clientes` | Conta os clientes únicos com compras concluídas. |
| `calcular_taxa_cancelamento` | Calcula a porcentagem de pedidos cancelados. |
| `categoria_maior_faturamento` | Identifica a categoria com maior faturamento. |

## ✨ Melhoria implementada

Além das funcionalidades principais, foi implementada uma ferramenta adicional chamada `categoria_maior_faturamento`.

Ela analisa as vendas concluídas, agrupa os valores por categoria e identifica qual delas apresentou o maior faturamento.

Dessa forma, o usuário pode perguntar ao assistente qual categoria vendeu mais, e a resposta é construída a partir dos cálculos realizados pelo Python.

## 📊 Fonte dos dados

Os dados utilizados no projeto foram obtidos a partir do repositório [namaca/data-pilot](https://github.com/namaca/data-pilot), na pasta `data`.

O arquivo original `sales.csv` é utilizado como base para as etapas de tratamento e análise.

## 📓 Notebook

O arquivo `main.ipynb` contém o processo de exploração e análise dos dados, permitindo acompanhar as etapas de preparação e transformação das informações.

---

**Data Pilot — Transformando dados de vendas em informações úteis.**