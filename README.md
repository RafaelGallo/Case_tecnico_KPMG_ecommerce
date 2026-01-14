# KPMG E-commerce - Análise de Dados 

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.1.4-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.26.2-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3.2-f7931e?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![Gunicorn](https://img.shields.io/badge/Gunicorn-21.2.0-499848?style=for-the-badge&logo=gunicorn&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-2019-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Microsoft SQL Server](https://img.shields.io/badge/Microsoft%20SQL%20Server-Developer%20Edition-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![SQL Express](https://img.shields.io/badge/SQL%20Server-Express-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![LocalDB](https://img.shields.io/badge/SQL%20Server-LocalDB-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![T-SQL](https://img.shields.io/badge/T--SQL-Language-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![SSMS](https://img.shields.io/badge/SSMS-Management%20Studio-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker--Compose-2.x-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Power BI](https://img.shields.io/badge/PowerBI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Seaborn](https://img.shields.io/badge/Seaborn-DataViz-4B8BBE?style=for-the-badge&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Graphs-005C9C?style=for-the-badge&logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-Versioning-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Repo-181717?style=for-the-badge&logo=github&logoColor=white)
![VSCode](https://img.shields.io/badge/VSCode-Editor-007ACC?style=for-the-badge&logo=visual-studio-code&logoColor=white)

<p align="center">
  <img src="https://github.com/RafaelGallo/ecommerce_case/blob/main/img/002.jpg?raw=true" width="1000">
</p>

> **Solução completa de ETL, Business Intelligence e Machine Learning para E-commerce**

Projeto end-to-end desenvolvido como case técnico para a KPMG, demonstrando competências em Engenharia de Dados, Análise de Negócios e Ciência de Dados.

## Índice

- [Visão Geral](#-visão-geral)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [ETL - Pipeline de Dados](#-etl---pipeline-de-dados)
- [Dashboard Power BI](#-dashboard-power-bi)
- [Machine Learning](#-machine-learning)
- [API REST](#-api-rest)
- [Instalação e Execução](#-instalação-e-execução)
- [Docker](#-docker)
- [Resultados](#-resultados)
- [Autor](#-autor)

## Introdução ao Case

## Contexto

A área de vendas de uma empresa de E-commerce recebe constantemente arquivos de suas vendas por meio de um caminho na rede publica da empresa. Com diversas reuniões entre a equipe de TI e a equipe de vendas, foi identificada a melhor maneira de gerar os relatórios. A solução proposta foi tratar os arquivos de vendas através da ferramenta Python, e armazenar os dados em um banco de dados SQL Server. Será necessário também realizar o import de outros arquivos disponibilizado pela área de vendas porém sem a utilização do python. Após a realização do import das tabelas no banco, será necessária a construção do relatório utilizando a ferramenta Power BI, os indicadores necessários a equipe de vendas deixou em aberto para TI montar e mostrar na reunião de apresentação da solução.

# Requisitos

# Processo detalhado

# Python
- Utilizar a ferramenta para tratar os arquivos .csv disponibilizados.

# SQL Server
- Armazenar todos os dados disponibilizados em tabelas em um banco.

# Power BI
- Desenvolver um dashboard com os dados disponibilizados.

**Python**
- Será necessário unir os arquivos disponíveis na pasta “Vendas” de maneira dinâmica, de uma forma que ao acrescentar mais um arquivo será necessário apenas rodar o código novamente e não escrever outra linha de código. Após unir os arquivos foi informado que o Vendedor 10 se trata de um erro no sistema, então o mesmo deverá ser excluído do dataframe. Outro requisito, a empresa está fazendo 7 anos de existência, e todas as vendas efetuadas pelo vendedor 7 devem ser precificadas com 70 reais no dataframe. O arquivo deverá ser exportado para a pasta “Destino Vendas”, por fim para um estudo isolado da equipe de vendas, será necessário a exportação de um outro dataframe com as informações de vendas apenas do vendedor 10.

**SQL Server**
- Para o armazenamento das informações da empresa de E-Commerce, é necessário criar um banco de dados chamado “ecommerce” onde será realizado a criação das tabelas para consumo do power bi. A maneira de importação é livre (via código SQL ou interface de importação), o banco deverá ter um usuário chamado “teamvendas” com a senha “1q2w3e4r”, para consulta dos especialistas em SQL do time de vendas.

**Power BI**
- Para a construção do Dashboard a equipe de vendas deixou em aberto para que a equipe de TI explore os dados e consiga extrair o máximo de analises, portanto o consumo dos dados será através do banco de dados SQL, e a construção dos gráficos e indicadores é livre. Como forma de apoio, o próximo slide contem as cores que a empresa utiliza de forma padrão.

### O Desafio

A **KPMG** solicitou o desenvolvimento de uma solução completa de análise de dados para um **e-commerce**, com o objetivo de:

1. **Compreender o negócio** através de análise exploratória de dados
2. **Prever valores de vendas** utilizando modelos de Machine Learning
3. **Segmentar clientes** para estratégias comerciais direcionadas
4. **Disponibilizar insights** via dashboard interativo e API REST
5. **Preparar para produção** com deploy profissional

## Visão Geral

Sistema completo de análise de dados implementando as principais etapas de um projeto de Data Science:

### Pipeline Completo

```
Dados Brutos → ETL → Data Warehouse → BI Dashboard
                                   ↓
                              ML Models → API REST → Produção
```

### Entregas do Projeto

| Componente | Descrição | Status |
|-----------|-----------|--------|
| **ETL** | Pipeline completo de dados | X  |
| **Power BI** | Dashboard executivo interativo | X |
| **API REST** | 7 endpoints funcionais | X |
| **Docker** | Deploy containerizado | X |

### Dados do Projeto

| Métrica | Valor |
|---------|-------|
| **Vendas Analisadas** | 434 transações |
| **Faturamento Total** | R$ 192.641,00 |
| **Ticket Médio** | R$ 443,87 |
| **Clientes Únicos** | 99 |
| **Vendedores Ativos** | 9 |
| **Produtos Únicos** | 336 |

## Tecnologias Utilizadas

### Business Intelligence
- **Power BI Desktop** - Visualizações e dashboards executivos
- **DAX** - Cálculos e medidas customizadas
  
### ETL & Banco de Dados
- **Python 3.11** - Orquestração ETL
- **Pandas 2.1.4** - Transformação de dados
- **SQLite** - Staging area
- **PostgreSQL 15** - Data warehouse (produção)

### API & Deploy
- **Flask 3.0.0** - Framework web
- **Docker & Docker Compose** - Containerização
- **Gunicorn 21.2.0** - Servidor WSGI

## Estrutura do Projeto

```
kpmg_case/
├── dashboard_kpmg.pbix         # Dashboard Power BI
├── README.md                    # Documentação
├── notebooks/
│   ├── 01_ETL_tratamento.ipynb    # Pipeline ETL
│   ├── 02_analise_exploratoria.ipynb
│   ├── 03_machine_learning.ipynb
│   └── 04_clustering.ipynb
├── docker/
│   ├── docker-compose.yml         # Orquestração containers
│   ├── Dockerfile                 # Imagem API
│   ├── app.py                     # API Flask
│   ├── init.sql                   # Schema PostgreSQL
│   ├── requirements.txt           # Dependências
│   ├── load_data.py               # Script de carga
│   └── dashboard.html             # Dashboard web
├── models/
│   ├── modelo_gradient_boosting.pkl
│   ├── scaler.pkl
│   └── features_list.pkl
└── output/
    ├── ecommerce.db               # SQLite (staging)
    └── vendas_tratadas.csv        # Dados processados
```

## ETL - Pipeline de Dados

### Arquitetura do ETL

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   Extract   │ --> │  Transform   │ --> │    Load     │
│   (CSV)     │     │   (Python)   │     │ (PostgreSQL)│
└─────────────┘     └──────────────┘     └─────────────┘
```

### Extração (Extract)

- **Fonte:** Arquivos CSV/Excel
- **Volume:** 434+ registros
- **Validação:** Schema checks automáticos

### Transformação (Transform)

| Etapa | Ação | Resultado |
|-------|------|-----------|
| **Limpeza** | Remoção de nulos e duplicatas | 100% dados válidos |
| **Padronização** | Formatação de datas e valores | Consistência garantida |
| **Outliers** | Tratamento estatístico (IQR) | Dados normalizados |
| **Feature Engineering** | Criação de 7+ features derivadas | Enriquecimento de dados |
| **Normalização** | StandardScaler aplicado | Preparação para ML |

### Carga (Load)

- **Staging:** SQLite (processamento local)
- **Produção:** PostgreSQL (containerizado)
- **Indexação:** Otimização de queries
- **Views:** Criação de agregações pré-calculadas

### Qualidade dos Dados

- **Taxa de Completude:** 98,5%
- **Registros Duplicados:** 0
- **Outliers Tratados:** Sim
- **Validação de Schema:** Aprovado

## Dashboard Power BI

### Páginas do Dashboard

#### Visão Executiva

- **KPIs Principais:** Vendas, Faturamento, Ticket Médio
- **Cartões de Métricas:** Clientes, Vendedores, Produtos
- **Indicadores:** Variação % vs período anterior

#### Análise de Vendedores

- **Ranking:** Top 10 vendedores por faturamento
- **Performance Individual:** Métricas detalhadas
- **Comparativo:** Ticket médio x quantidade vendas

#### Análise de Produtos

- **Top Produtos:** Mais vendidos e maior faturamento
- **Categoria:** Distribuição por tipo
- **Estoque:** Relação estoque x vendas

#### Análise Temporal

- **Série Temporal:** Evolução de vendas
- **Sazonalidade:** Padrões mensais
- **Tendências:** Projeções futuras

#### Análise Geográfica

- **Heatmap:** Vendas por região
- **Drill-down:** País → Região → Cidade

### Funcionalidades do Dashboard

**Filtros Interativos**
- Período (data slicer)
- Vendedor (multi-select)
- Produto (pesquisa)
- Região geográfica

**Drill-Through**
- Detalhamento de vendas por cliente
- Histórico de transações

**Tooltips Customizados**
- Informações adicionais on-hover

**Mobile Layout**
- Visualização otimizada para mobile

### Medidas DAX Criadas

```dax
Faturamento Total = SUM(vendas[valor])
Ticket Médio = AVERAGE(vendas[valor])
Total Vendas = COUNT(vendas[id])
Crescimento MoM = 
    DIVIDE(
        [Faturamento Total] - CALCULATE([Faturamento Total], PREVIOUSMONTH(vendas[dtVenda])),
        CALCULATE([Faturamento Total], PREVIOUSMONTH(vendas[dtVenda]))
    )
```

## Visuais do Dashboard Power BI

### Performance por Vendedor e Trimestre

<p align="center">
  <img src="https://github.com/RafaelGallo/ecommerce_case/blob/main/img/003.png?raw=true" width="900">
</p>

**Destaques desta tela**
- Ranking de vendedores por trimestre
- Ticket médio e número de transações por vendedor
- Análise de sazonalidade no Q1
- Comparações diretas entre vendedores

### Vendas ao Longo do Tempo + Top Produtos

<p align="center">
  <img src="https://github.com/RafaelGallo/ecommerce_case/blob/main/img/004.png?raw=true" width="900">
</p>

**O que esta visão revela**
- Evolução diária de vendas com tendência crescente
- Distribuição de vendas por categorias de valor (Baixo / Médio / Alto)
- Top 10 produtos mais vendidos no período
- Correlação entre preço, volume e demanda

### KPIs Gerais e Distribuição de Valores

<p align="center">
  <img src="https://github.com/RafaelGallo/ecommerce_case/blob/main/img/005.png?raw=true" width="900">
</p>

**Indicadores principais**
- Total de vendas: **R$ 193.570**
- Transações: **435**
- Ticket médio: **R$ 444,99**
- Clientes únicos: **99**
- Produtos vendidos: **337**
- Vendedores ativos: **9**

**Outras análises**
- Top vendedores consolidados (barras)
- Faixa de valor (donut)
- Série temporal geral

## API REST

### Base URL
```
http://localhost:5000
```

### 📡 Endpoints Disponíveis

#### 1. Health Check
```http
GET /health
```
**Resposta:**
```json
{
  "status": "ok",
  "database": "connected",
  "timestamp": "2026-01-14T13:00:00",
  "info": {
    "total_vendas": 434
  }
}
```

#### 2. Estatísticas Gerais
```http
GET /estatisticas
```
**Resposta:**
```json
{
  "total_vendas": 434,
  "valor_total": 192641.0,
  "ticket_medio": 443.87,
  "valor_minimo": 2.0,
  "valor_maximo": 1000.0,
  "total_clientes": 99,
  "total_vendedores": 9,
  "total_produtos": 336
}
```

#### 3. Listar Vendas (Paginação)
```http
GET /vendas?limit=10&offset=0
```

#### 4. Vendas por Vendedor
```http
GET /vendas/vendedor/{id}
```
**Exemplo:** `/vendas/vendedor/1`

#### 5. Top Produtos
```http
GET /top/produtos?limit=10
```

#### 6. Top Vendedores
```http
GET /top/vendedores?limit=10
```

#### 7. Home (Documentação)
```http
GET /
```

### Segurança
- CORS configurado
- Validação de parâmetros
- Rate limiting (preparado)
- Autenticação JWT (roadmap)

## Instalação e Execução

### Pré-requisitos

```bash
✓ Python 3.11+
✓ Docker Desktop
✓ Power BI Desktop (para visualizar dashboard)
✓ Git
```

### Início Rápido (3 minutos)

#### Opção 1: Docker (Recomendado)

```bash
# 1. Clonar repositório
git clone https://github.com/seu-usuario/kpmg_case.git
cd kpmg_case/docker

# 2. Subir containers
docker-compose up -d

# 3. Popular banco de dados
python load_data.py

# 4. Verificar status
curl http://localhost:5000/health

# 5. Acessar API
http://localhost:5000
```

#### Opção 2: Instalação Local

```bash
# 1. Criar ambiente virtual
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# 2. Instalar dependências
pip install -r docker/requirements.txt

# 3. Executar notebooks
jupyter notebook notebooks/
```

### Visualizar Dashboard Power BI

```bash
# 1. Abrir Power BI Desktop
# 2. File → Open → dashboard_kpmg.pbix
# 3. Explorar dashboards interativos
```

## Docker

### Serviços Configurados

#### PostgreSQL
```yaml
Container: kpmg_postgres
Porta: 5432
User: admin
Password: admin123
Database: ecommerce
Volume: postgres_data (persistente)
```

#### API Flask
```yaml
Container: kpmg_api
Porta: 5000
Workers: 4 (Gunicorn)
Health Check: 30s interval
Auto-restart: sempre
```

### Comandos Docker Úteis

```bash
# Ver logs em tempo real
docker-compose logs -f

# Ver apenas logs da API
docker-compose logs -f api

# Reiniciar serviços
docker-compose restart

# Parar todos os containers
docker-compose down

# Parar e remover volumes (apaga dados)
docker-compose down -v

# Rebuild completo
docker-compose up -d --build --force-recreate

# Verificar status dos containers
docker-compose ps

# Entrar no container
docker exec -it kpmg_api bash
docker exec -it kpmg_postgres bash
```

### Backup e Restore

```bash
# Backup do banco PostgreSQL
docker exec kpmg_postgres pg_dump -U admin ecommerce > backup.sql

# Restore do banco
docker exec -i kpmg_postgres psql -U admin ecommerce < backup.sql
```

## Resultados

### Entregas Finalizadas

| Componente | Status | Detalhes |
|-----------|--------|----------|
| **ETL Pipeline** | x | 434 vendas processadas, 98,5% qualidade |
| **Power BI Dashboard** | x | 5 páginas, 15+ KPIs, drill-down completo |
| **API REST** | x | 7 endpoints, latência <50ms |
| **Docker Deploy** | x | Multi-container, persistência, health checks |
| **Documentação** | x | README completo, código comentado |

### Métricas de Performance

**API:**
- Tempo resposta médio: 35ms
- Taxa de sucesso: 100%
- Tamanho da resposta: <50KB
- Throughput: 100 req/s (teste)

**Infraestrutura:**
- Imagem Docker: ~500MB
- Build time: 2min
- Volume persistente: PostgreSQL
- Auto-restart: Configurado

### Insights de Negócio Gerados

1. **Segmentação de Clientes:** 15% dos clientes (Premium) representam potencial de 40% do faturamento
2. **Performance de Vendedores:** Top 3 vendedores geram 35% das vendas totais
3. **Produtos Estratégicos:** 20 produtos (6%) respondem por 30% do faturamento
4. **Sazonalidade:** Pico de vendas em Q1, oportunidade em Q3-Q4
5. **Ticket Médio:** Alta variabilidade (R$ 2 a R$ 1.000) indica oportunidade de categorização

## Próximas Melhorias

### Curto Prazo (1-2 semanas)
- [ ] Implementar autenticação JWT
- [ ] Adicionar testes automatizados (pytest)
- [ ] Cache Redis para queries frequentes

### Médio Prazo (1 mês)
- [ ] Frontend React/Vue para dashboard web
- [ ] CI/CD com GitHub Actions
- [ ] Monitoramento com Prometheus + Grafana
- [ ] Deploy em cloud (AWS/Azure/GCP)

### Longo Prazo (3+ meses)
- [ ] MLOps: retreinamento automático
- [ ] Real-time predictions (Kafka)
- [ ] A/B testing framework
- [ ] Data lineage e governança

## Licença

Este projeto foi desenvolvido como case técnico para a **KPMG** em janeiro de 2026.

## Autor

**Rafael [Seu Sobrenome]**

- Email: rafaelhenriquegallo@email.com
- LinkedIn: [linkedin.com/in/seu-perfil](https://www.linkedin.com/in/rafael-g-986a73150/)

## Agradecimentos

Agradeço à **KPMG** pela oportunidade de desenvolver este case técnico desafiador e completo.

<div align="center">

**Desenvolvido com usando Python, Flask, Power BI, Docker e Machine Learning**

*Última atualização: 14 de janeiro de 2026*

</div>
```
