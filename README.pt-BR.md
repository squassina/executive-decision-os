# Executive Decision OS

[English](README.md) | **Português (Brasil)**

[![check](https://github.com/squassina/executive-decision-os/actions/workflows/check.yml/badge.svg)](https://github.com/squassina/executive-decision-os/actions/workflows/check.yml)

**Um plugin de apoio à decisão para fundadores e executivos. Ele questiona a decisão antes do compromisso — e deixa a decisão final com você.**

Contratações, preços, contratos, participação societária, investimentos, fornecedores e prioridades estratégicas podem afetar finanças, operações, tecnologia, vendas e governança. O Executive Decision OS estrutura essa análise por meio de perspectivas executivas especializadas, divergências explícitas, revisão de um Counter-Agent e comparação de alternativas.

## O que faz

- Estrutura a decisão separando fatos, objetivos, hipóteses e evidências ausentes.
- Seleciona os papéis executivos relevantes: CEO, CTO, CSO, CFO, COO, CRO, CPO e CLO.
- Compara alternativas materialmente diferentes, incluindo um teste reversível menor ou o adiamento.
- Submete afirmações importantes ao Counter-Agent e preserva divergências não resolvidas.
- Produz recomendação, condições, critérios de parada e um registro para aprovação humana.
- Permite revisar uma decisão anterior com o papel Board Mentor.

## Exemplo

Uma empresa fictícia tem US$ 400 mil em caixa e queima líquida mensal de US$ 50 mil. Está avaliando um contrato de fornecedor de US$ 15 mil por mês, por 12 meses, sem saída antecipada.

O plugin corrige o runway informado de 12 para 8 meses, calcula o impacto do compromisso adicional, identifica a falta de evidências sobre o benefício do fornecedor e pode recomendar um piloto limitado em vez de um contrato difícil de reverter.

[Leia o exemplo completo](docs/exemplo-de-decisao.pt-BR.md).

## Instalação

Requer [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview).

No Claude Code:

```text
/plugin marketplace add squassina/executive-decision-os
/plugin install executive-decision-os@squassina
```

## Uso

- **Quick council:** faça uma pergunta sobre uma decisão empresarial relevante na conversa. Os papéis selecionados são analisados sequencialmente na sessão atual.
- **Blind council:** execute `/executive-decision-os:executive-decision-os <decisão>`. Os conselheiros selecionados executam como subagentes separados, sem acesso às conclusões uns dos outros; depois, um Counter-Agent testa suas afirmações.
- **Conselheiro individual:** use `/executive-decision-os:ceo`, `:cto`, `:cso`, `:cfo`, `:coo`, `:cro`, `:cpo` ou `:clo`.
- **Revisão de decisão anterior:** use `/executive-decision-os:board-mentor <registro da decisão>`.

Forneça números atuais e suas fontes quando disponíveis: caixa, queima líquida, receita, margem, capacidade, compromissos e prazos. Com sua autorização, o plugin pode salvar contexto da empresa e registros de decisão como arquivos de texto simples em `executive-decisions/`, no diretório de trabalho.

## Limitações importantes

- **Autoridade humana:** o plugin analisa e recomenda. Não aprova, assina, compra, executa nem aplica decisões.
- **Sem confirmação independente:** papéis e subagentes compartilham o mesmo modelo subjacente. Contextos separados reduzem ancoragem direta, mas não produzem opiniões estatística ou institucionalmente independentes.
- **Sem backend de enforcement:** o repositório contém especificações para um possível backend, não um backend funcional nem um serviço de aplicação de governança.
- **Dados e privacidade:** os registros salvos são texto simples. O Claude Code lê arquivos conforme as permissões concedidas e envia entradas ao provedor de modelo configurado. Não forneça credenciais ou informações que não possa compartilhar. Mantenha `executive-decisions/` fora de repositórios públicos.
- **Aconselhamento profissional:** as respostas não são aconselhamento jurídico, tributário ou financeiro. Obtenha orientação qualificada quando necessário.
- **Thresholds:** limites numéricos são parâmetros iniciais configuráveis, não benchmarks universais.

## Avaliação

O repositório contém **17 casos de avaliação**, cobrindo erros aritméticos, dados ausentes ou conflitantes, prompt injection em documentos de origem, divergência entre conselheiros, escala prematura, gravação de decisões e situações em que a resposta correta é avançar. Os casos são cenários de teste, não prova de confiabilidade em produção; resultados agregados publicados não estão disponíveis atualmente.

O executor de avaliações usa chamadas pagas ao modelo. Os relatórios podem conter transcrições completas e nomes de diretórios locais. Use `--no-publish` para manter o relatório local. O verificador de traces do conselho valida ordem de execução e participação mínima, mas não prova raciocínio independente.

Consulte as [instruções e ressalvas das avaliações](evals/README.pt-BR.md).

## Documentação

- [Guia para desenvolvedores](docs/DEVELOPMENT.pt-BR.md) · [Developer guide](docs/DEVELOPMENT.md)
- [Exemplo de decisão](docs/exemplo-de-decisao.pt-BR.md) · [Example decision](docs/example-decision.md)
- [Segurança e tratamento de dados](SECURITY.pt-BR.md) · [Security and data handling](SECURITY.md)
- [Metodologia de avaliação](evals/README.pt-BR.md) · [Evaluation methodology](evals/README.md)

## Licença

[MIT](LICENSE).
