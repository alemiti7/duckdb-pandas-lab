<div align="center">

# 🦆 DuckDB + Pandas Lab

### Processe gigabytes de dados com SQL puro — mesmo com 8 GB de RAM

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://python.org)
[![DuckDB](https://img.shields.io/badge/DuckDB-1.4.4%2B-FFF000?logo=duckdb&logoColor=black)](https://duckdb.org)
[![Pandas](https://img.shields.io/badge/Pandas-1.5%2B-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![License](https://img.shields.io/badge/Licença-MIT-green)](LICENSE)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alemiti7/duckdb-pandas-lab/blob/main/notebooks/lab_duckdb_pandas.ipynb)

</div>

---

## 🎯 O que você vai aprender

Este laboratório prático ensina a usar o **DuckDB** — um banco de dados analítico embutido em Python — para manipular grandes volumes de dados de forma eficiente, sem precisar de servidores externos nem de máquinas caras.

| Seção | Tópico | Habilidade |
|-------|--------|------------|
| 1 | Configuração do ambiente | Instalar e verificar dependências |
| 2 | Banco de dados persistente | Criar, inserir e consultar dados em arquivo `.db` |
| 3 | Integração com Pandas | Rodar SQL diretamente sobre DataFrames |
| 4 | Processamento de arquivos grandes | Ler CSVs enormes sem estourar a RAM |
| 5 | Desafio prático | Aplicar o conhecimento sozinho |
| Extras | JOIN, janelas, `EXPLAIN ANALYZE`, CSV brasileiro | Ir além do básico |
| 6 | Referência de comandos | Consulta rápida para o dia a dia |

Há também o notebook [`pesquisa_de_precos.ipynb`](notebooks/pesquisa_de_precos.ipynb): resumo de cotações (menor, média, mediana, dispersão) com dados fictícios.

---

## 💡 Por que DuckDB?

```
Problema clássico com Pandas:
┌────────────────────────────────────────────────┐
│  df = pd.read_csv("5gb_de_dados.csv")          │
│  # 💀 Carrega TUDO na RAM antes de filtrar     │
│  # RAM necessária: ~5 GB + overhead do Python  │
└────────────────────────────────────────────────┘

Solução com DuckDB:
┌────────────────────────────────────────────────┐
│  duckdb.sql("""                                │
│      SELECT produto, SUM(valor)                │
│      FROM '5gb_de_dados.csv'                   │
│      WHERE status = 'Ativo'                    │
│      GROUP BY produto                          │
│  """).df()                                     │
│  # ✅ Lê em blocos, sem carregar o arquivo todo            │
│  # ✅ Resultado: pouquíssimas linhas           │
└────────────────────────────────────────────────┘
```

O DuckDB processa o arquivo em **blocos**, direto do disco. O consumo de memória depende da consulta; por padrão ele pode usar até cerca de 80% da RAM, e é possível limitar com `SET memory_limit='256MB'`.

---

## 🚀 Como executar

### Opção 1 — Google Colab (zero instalação)
Clique no badge "Open in Colab" no topo desta página. Se a versão do DuckDB no Colab for antiga, rode `!pip install -U duckdb`.

### Opção 2 — Localmente

```bash
# Clone o repositório
git clone https://github.com/alemiti7/duckdb-pandas-lab.git
cd duckdb-pandas-lab

# Instale as dependências
pip install -r requirements.txt

# Abra o Jupyter
jupyter notebook notebooks/lab_duckdb_pandas.ipynb
```

### Opção 3 — VS Code com extensão Jupyter

Abra o arquivo `.ipynb` diretamente no VS Code. Ele executa notebooks nativamente sem precisar do Jupyter instalado separadamente.

---

## 📁 Estrutura do Repositório

```
duckdb-pandas-lab/
│
├── 📓 notebooks/
│   ├── lab_duckdb_pandas.ipynb   # Notebook principal do laboratório
│   └── pesquisa_de_precos.ipynb  # Aplicação: resumo de cotações
│
├── 📊 dados/
│   └── cotacoes_exemplo.csv      # Dados fictícios
│
├── 🔧 scripts/
│   └── benchmark.py              # Tempo e memória: DuckDB x pandas
│
├── 📄 requirements.txt            # Dependências Python
├── 📄 .gitignore                  # Arquivos a ignorar (*.db, *.parquet, etc.)
└── 📄 README.md                   # Este arquivo
```

---

## ⚙️ Requisitos

```
duckdb>=1.4.4
pandas>=1.5.0
numpy>=1.23.0
pyarrow>=14.0
jupyter>=1.0.0
```

> Notebooks executados com Python 3.13, DuckDB 2.0.1 e pandas 3.0.5 no Linux, e também com DuckDB 1.4.4 e pandas 3.1.2.

---

## 🏆 Benchmark

Dados sintéticos, Linux com 2 núcleos, uma execução de cada. A memória é o pico do processo, incluindo as bibliotecas.

| Abordagem | 500 mil linhas (16 MB) | 10 milhões (329 MB) |
|---|---|---|
| DuckDB | 0,20 s / 172 MB | 1,41 s / 312 MB |
| pandas padrão | 0,41 s / 232 MB | 6,40 s / 1.661 MB |
| pandas com `engine="pyarrow"` | 0,14 s / 278 MB | 1,96 s / 2.021 MB |

Em arquivos pequenos o pandas com PyArrow pode ser mais rápido; nos grandes, o DuckDB usa bem menos memória.
Para medir na sua máquina:

```bash
python scripts/benchmark.py 10000000
```

---

## 🗺️ Próximos passos

- [ ] Ler cotações de planilha Excel no notebook de pesquisa de preços
- [ ] Criar um notebook de conciliação entre extrato do SIAFEM e controle interno (dados fictícios)

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se livre para:

- 🐛 Abrir uma *issue* se encontrar algum erro
- 💡 Sugerir novos exercícios ou seções
- 🔀 Enviar um *pull request* com melhorias

---

## 📄 Licença

Distribuído sob a licença MIT. Veja [`LICENSE`](LICENSE) para mais informações.

---
## Contato
**Alexandre Mitsuru Nikaitow**  
📧 alemiti@gmail.com

<div align="center">
  Feito para a comunidade de dados 🇧🇷 &nbsp;•&nbsp; Bons estudos! 🚀
</div>
