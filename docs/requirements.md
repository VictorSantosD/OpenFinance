# Engenharia de Requisitos

## 1. Problema

A organização manual de transações financeiras é
uma atividade repetitiva, demorada e sujeita a erros.

## 2. Objetivo

Automatizar a classificação de transações financeiras
e apresentar informações que auxiliem o usuário na
compreensão de seus hábitos de consumo.

## 3. Ator principal

Usuário individual.

## 4. Requisitos funcionais

| ID | Descrição | Prioridade |
|---|---|---|
| RF01 | Importar extratos CSV | Alta |
| RF02 | Validar dados importados | Alta |
| RF03 | Classificar transações automaticamente | Alta |
| RF04 | Alterar categorias manualmente | Alta |
| RF05 | Armazenar transações | Alta |
| RF06 | Identificar possíveis duplicidades | Alta |
| RF07 | Calcular receitas, despesas e saldo | Alta |
| RF08 | Gerar gráficos por categoria | Alta |
| RF09 | Filtrar transações | Média |
| RF10 | Exportar transações | Média |
| RF11 | Excluir transações | Média |
| RF12 | Treinar e avaliar o classificador | Média |

## 5. Requisitos não funcionais

| ID | Descrição |
|---|---|
| RNF01 | Respeitar os princípios SOLID |
| RNF02 | Utilizar Clean Architecture |
| RNF03 | Possuir testes automatizados |
| RNF04 | Funcionar sem APIs de IA pagas |
| RNF05 | Processar dados financeiros localmente |
| RNF06 | Possuir documentação técnica |
| RNF07 | Utilizar tipagem estática |
| RNF08 | Possuir integração contínua |
| RNF09 | Apresentar interface intuitiva |
| RNF10 | Manter o domínio independente da infraestrutura |

## 6. Regras de negócio

- RN01: Toda transação deve possuir data, descrição e valor.
- RN02: Toda transação deve ser uma receita ou despesa.
- RN03: Despesas devem possuir uma categoria, ainda que
  identificada como não classificada.
- RN04: Possíveis duplicidades devem ser sinalizadas
  antes da contabilização.
- RN05: O usuário pode alterar a categoria atribuída.
- RN06: Classificações manuais prevalecem sobre automáticas.
- RN07: O saldo corresponde às receitas menos as despesas.
- RN08: Transações inválidas não devem ser armazenadas.
- RN09: Valores monetários devem possuir precisão de centavos.
- RN10: Dados financeiros não devem ser enviados a serviços externos.
- RN11: Classificações de baixa confiança exigem revisão.
- RN12: Correções manuais poderão auxiliar novos treinamentos.

## 7. Contrato de entrada

O arquivo CSV deverá possuir as seguintes colunas:

| Campo | Tipo |
|---|---|
| date | Date |
| description | String |
| amount | Decimal |

### Convenções

- Codificação UTF-8.
- Separador de colunas: vírgula.
- Separador decimal: ponto.
- Data no formato YYYY-MM-DD.
- Moeda: BRL.
- Valores positivos representam receitas.
- Valores negativos representam despesas.
- Valores iguais a zero são inválidos.
- Valores com mais de duas casas decimais são inválidos.
- Colunas adicionais serão ignoradas.
- Registros inválidos deverão ser relatados.

## 8. Metas de qualidade

- Cobertura mínima de 80% no domínio e na aplicação.
- Importação de 10.000 registros em até 10 segundos,
  em ambiente de teste documentado.
- Aprovação nas verificações do Ruff e Mypy.
- Precisão monetária de centavos.
- Avaliação do modelo com precision, recall, F1-score
  e matriz de confusão.

## 9. Fora do escopo inicial

- Autenticação.
- Múltiplos usuários.
- Integração bancária.
- Integração com serviços de Open Finance.
- Aplicativo mobile.
- Banco de dados em nuvem.
- Conciliação bancária.
- Transferências entre contas próprias.