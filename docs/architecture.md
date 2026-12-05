# Arquitetura de Software

## 1. Estilo arquitetural

O OpenFinance será desenvolvido como um monólito
modular, utilizando Clean Architecture e conceitos
de Ports and Adapters.

## 2. Objetivos arquiteturais

- Baixo acoplamento.
- Alta coesão.
- Separação de responsabilidades.
- Independência de frameworks.
- Facilidade de manutenção.
- Testabilidade.
- Extensibilidade.

## 3. Camadas

### Domain

Contém as entidades e regras de negócio.

Não deve depender de frameworks, bibliotecas de
infraestrutura ou interfaces gráficas.

### Application

Contém os casos de uso e as abstrações necessárias
para executar as operações do sistema.

Depende da camada de domínio.

### Infrastructure

Contém implementações concretas de persistência,
importação de dados e classificação de transações.

Implementa as abstrações definidas pelas camadas internas.

### Presentation

Contém a interface do usuário, desenvolvida com Streamlit.

Deve delegar as operações aos casos de uso da aplicação.

## 4. Regra de dependência

As dependências de código devem apontar para
as camadas internas.

O domínio não deve conhecer detalhes de infraestrutura.

A composição das dependências será realizada
externamente no arquivo bootstrap.py.

## 5. Padrões de projeto previstos

| Padrão | Aplicação |
|---|---|
| Strategy | Algoritmos de classificação |
| Adapter | Importadores de extratos |
| Repository | Abstração da persistência |
| Factory | Seleção de implementações quando necessária |
| Dependency Injection | Composição das dependências |

## 6. Decisões técnicas

- Utilização de Decimal para valores monetários.
- Armazenamento de valores em centavos no SQLite.
- Classificação híbrida por regras e Machine Learning.
- Processamento integralmente local.
- Utilização de CSV padronizado na primeira versão.
- Desenvolvimento incremental e orientado a testes.

## 7. Estratégia de testes

- Testes unitários para regras de negócio.
- Testes de integração para importação e persistência.
- Repositórios em memória quando apropriado.
- Avaliação do modelo de Machine Learning.
- Integração contínua com GitHub Actions.

## 8. Evolução arquitetural

As decisões arquiteturais serão registradas em ADRs
(Architecture Decision Records).

Novas abstrações serão introduzidas conforme necessidades
concretas, evitando complexidade desnecessária.