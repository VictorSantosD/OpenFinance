# ADR 003 - Precisão de valores monetários

## Status

Aceito.

## Contexto

Valores monetários precisam ser representados
com precisão para evitar inconsistências em
cálculos financeiros.

O uso de números de ponto flutuante pode
introduzir erros de representação.

## Alternativas consideradas

- Float.
- Decimal.
- Números inteiros representando centavos.

## Decisão

Utilizar Decimal nas regras de negócio e
números inteiros representando centavos
na persistência com SQLite.

A conversão será responsabilidade da camada
de infraestrutura.

## Consequências positivas

- Precisão monetária.
- Consistência nos cálculos.
- Prevenção de erros de ponto flutuante.

## Consequências negativas

- Necessidade de conversão entre representações.
- Necessidade de validação dos valores monetários.