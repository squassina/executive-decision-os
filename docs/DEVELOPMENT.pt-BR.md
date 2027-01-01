# Guia para desenvolvedores

[English](DEVELOPMENT.md) | **Português (Brasil)**

Este documento descreve a estrutura do repositório, a arquitetura do plugin, a validação local e o fluxo de avaliação. A apresentação voltada aos visitantes está em [README.pt-BR.md](../README.pt-BR.md).

## Requisitos

- Git
- Python 3
- [uv](https://docs.astral.sh/uv/) para o comando de validação de JSON Schema
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) para validação do plugin e avaliações baseadas em modelo

O plugin é composto principalmente por instruções e material de referência em Markdown. Não há servidor de aplicação, banco de dados, serviço de telemetria ou pacote de runtime para implantar.

## Estrutura do repositório

| Caminho | Finalidade |
| --- | --- |
| `.claude-plugin/plugin.json` | Metadados e versão do plugin |
| `.claude-plugin/marketplace.json` | Metadados do marketplace |
| `skills/` | Skill principal do conselho e skills individuais dos conselheiros executivos |
| `skills/executive-decision-os/SKILL.md` | Instruções principais de fluxo e orquestração |
| `skills/executive-decision-os/references/` | Governança, regras operacionais, metodologia, papéis, templates e referências de domínio |
| `docs/example-decision.md` | Exemplo fictício de ponta a ponta |
| `evals/` | Prompts de cenários, fixtures e graders |
| `scripts/check-refs.py` | Valida referências locais e thresholds configurados |
| `scripts/check-council.py` | Verifica a estrutura do trace do conselho e inclui um self-test |
| `scripts/test-schema.py` | Valida exemplos do contrato de decisão contra JSON Schema |
| `.github/workflows/check.yml` | Fluxo de validação de CI |

Os arquivos em `skills/executive-decision-os/references/backend/` e `assets/decision-contracts.schema.json` especificam um possível backend de enforcement. São artefatos de design, não um serviço implementado.

## Arquitetura e execução

1. O Claude Code carrega o plugin e as instruções da skill.
2. A skill principal estrutura uma decisão relevante, carrega os arquivos de referência aplicáveis e seleciona os papéis executivos pertinentes.
3. Um quick council produz análises sequenciais dos papéis na sessão atual. Um blind council inicia subagentes separados, quando há suporte, para que cada especialista receba o enquadramento neutro sem conhecer as conclusões dos demais.
4. O Counter-Agent testa as afirmações dos especialistas no fluxo de blind council.
5. A skill principal sintetiza alternativas, riscos, divergências e critérios de parada; em seguida, deixa a decisão pendente para o ser humano.
6. Com aprovação explícita do usuário, a skill pode gravar contexto da empresa e registros de decisão em `executive-decisions/`.

Todos os papéis compartilham o modelo subjacente configurado. Subagentes separados fornecem separação de contexto, não validação independente do modelo. O plugin não possui backend que imponha aprovações ou execute decisões.

## Instalação para desenvolvimento local

Clone o repositório e adicione-o como marketplace local no Claude Code:

```text
/plugin marketplace add .
/plugin install executive-decision-os@squassina
```

Para o comportamento dos comandos e opções de instalação, consulte a documentação atual do plugin Claude Code. O README principal documenta o caminho de instalação pelo marketplace público.

## Validação

Execute as verificações usadas pela CI:

```bash
python3 scripts/check-refs.py
python3 scripts/check-council.py --self-test
uv run --with jsonschema python3 scripts/test-schema.py
claude plugin validate .
```

O workflow de CI executa esses comandos em pushes e pull requests. Ele instala o Claude Code no ambiente do GitHub Actions antes da validação do plugin.

## Avaliações baseadas em modelo

Execute todos os casos de avaliação com e sem o plugin:

```bash
claude plugin eval . --scaffold --allow-tools Write --judge-model sonnet
```

Isso utiliza execuções pagas de modelo. Execute um único caso com `--case <name>`; use `--ablation none` para ignorar as execuções sem o plugin. Os relatórios podem incluir transcrições completas e nomes de diretórios locais. Adicione `--no-publish` para manter o relatório local.

Para verificações repetidas dos traces do conselho:

```bash
claude plugin eval . --tag council --runs 5 --ablation none --scaffold --allow-tools Write --judge-model sonnet --keep-temp --no-publish -j 4
python3 scripts/check-council.py evals/results/<run>/aggregate-result.json
```

O checker valida o trace de `blind-council`: participação mínima de especialistas, execução sobreposta dos especialistas e execução do Counter-Agent por último, com as respostas dos especialistas. Ele não consegue determinar se o raciocínio do modelo é independente ou correto.

Leia [evals/README.pt-BR.md](../evals/README.pt-BR.md) antes de executar avaliações. O documento descreve os casos, a interpretação dos graders, as limitações de amostras pequenas e o comportamento que bloqueia uma release.

## Dados e segurança

O plugin não possui servidor, hooks ou telemetria. O Claude Code acessa arquivos conforme as permissões concedidas pelo usuário e envia as entradas do modelo ao provedor configurado. O contexto da empresa e os registros de decisão são arquivos de texto simples e só são gravados após aprovação do usuário.

Não faça commit de contexto real da empresa nem de registros de decisão. Adicione `executive-decisions/` ao `.gitignore` do projeto correspondente. Não inclua credenciais, identificadores pessoais ou informações sensíveis em prompts ou arquivos de contexto. Consulte [SECURITY.pt-BR.md](../SECURITY.pt-BR.md).

## Orientações para contribuição

- Mantenha as afirmações da documentação pública alinhadas com a skill e os arquivos de referência reais.
- Atualize a validação de referências ou as fixtures de schema quando alterar seus contratos.
- Adicione ou revise casos de avaliação ao alterar comportamentos relevantes de decisão.
- Não descreva a separação de papéis como confirmação independente.
- Não alegue enforcement por backend, confiabilidade em produção ou sucesso em avaliações sem evidências.
