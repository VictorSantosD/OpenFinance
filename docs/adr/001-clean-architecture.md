# ADR 001 - Adoção da Clean Architecture

## Status

Aceito.

## Contexto

O OpenFinance precisa possuir regras de negócio
independentes das tecnologias utilizadas para
interface, persistência e Machine Learning.

## Alternativas consideradas

- Arquitetura tradicional em camadas.
- Clean Architecture.
- Arquitetura de microsserviços.

## Decisão

Adotar Clean Architecture com conceitos de
Ports and Adapters, organizada em um monólito modular.

O sistema será dividido em quatro camadas:

- Domain.
- Application.
- Infrastructure.
- Presentation.

As dependências de código deverão apontar
para as camadas internas.

## Consequências positivas

- Baixo acoplamento.
- Maior testabilidade.
- Facilidade de manutenção.
- Independência de frameworks.
- Facilidade de substituição de implementações.

## Consequências negativas

- Maior quantidade de arquivos e módulos.
- Necessidade de abstrações adicionais.
- Maior esforço inicial de desenvolvimento.