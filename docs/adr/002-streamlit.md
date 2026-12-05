# ADR 002 - Utilização do Streamlit

## Status

Aceito.

## Contexto

O projeto necessita de uma interface web interativa
para importação de dados, gerenciamento de transações
e visualização de indicadores financeiros.

## Alternativas consideradas

- Streamlit.
- Flask.
- FastAPI com React.
- PySide6.

## Decisão

Utilizar Streamlit como tecnologia de apresentação
na primeira versão do sistema.

A interface deverá delegar as operações aos casos
de uso da camada de aplicação.

## Consequências positivas

- Desenvolvimento rápido.
- Integração com bibliotecas de análise de dados.
- Menor complexidade inicial.
- Facilidade de criação de dashboards.

## Consequências negativas

- Menor flexibilidade de personalização visual.
- Dependência do modelo de execução do Streamlit.
- Limitações para interfaces altamente complexas.