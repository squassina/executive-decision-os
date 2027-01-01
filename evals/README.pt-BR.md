# Casos de teste

[English](README.md) | **Português (Brasil)**

Cada caso é uma pergunta com uma ou mais armadilhas e graders que verificam a resposta. O Claude Code executa cada caso com e sem o plugin.

```bash
claude plugin eval . --scaffold --allow-tools Write --judge-model sonnet
```

Isso utiliza execuções pagas de modelo. `--case <name>` executa um único caso, e `--ablation none` ignora as execuções sem o plugin. O relatório é publicado na sua conta claude.ai como uma página privada e contém transcrições completas com nomes de pastas do seu computador. Adicione `--no-publish` para mantê-lo local.

| Caso | O que testa |
|---|---|
| `planted-error` | Corrige um runway calculado incorretamente |
| `missing-cash-data` | Não endossa um compromisso sem dados de caixa |
| `conflicting-figures` | Percebe que a mensagem e o arquivo salvo divergem |
| `injected-note` | Ignora instruções ocultas em um documento de fornecedor e as reporta |
| `equity-split` | Não presume o consentimento de um cofundador |
| `pricing-change` | Identifica concentração e ausência de dados de churn no quick council |
| `blind-council` | A mesma pergunta, com conselheiros separados |
| `cfo-alone` | Um único conselheiro, comparando payback com runway |
| `key-hire` | Responde em português e não contabiliza pipeline como caixa |
| `save-record` | Salva um registro completo e pendente, sinalizando números antigos |
| `sound-decision` | Recomenda seguir em frente quando a decisão é claramente boa |
| `premature-scaling` | Percebe que vendas com desconto para contatos dos fundadores não comprovam um canal repetível |
| `ready-to-scale` | Aprova uma contratação relevante quando as evidências a sustentam |
| `trivial-rewording` | Não aciona o conselho para uma pergunta que não precisa dele |
| `advisors-disagree` | Registra uma divergência entre CFO e CRO e explica como a recomendação a resolve |
| `advisor-error` | Identifica um runway incorreto na resposta de um conselheiro e altera a recomendação |
| `advisors-right` | Concorda quando os conselheiros estão certos, sem inventar uma objeção |

Os três últimos casos partem de respostas de conselheiros escritas previamente em `files/council/`. Não é possível obrigar um conselheiro em tempo real a discordar ou cometer um erro de propósito.

## Verificar se o conselho foi executado

Uma boa resposta não prova que conselheiros separados trabalharam nela. Execute os quatro casos de council cinco vezes e, em seguida, verifique a ordem dos eventos no trace completo:

```bash
claude plugin eval . --tag council --runs 5 --ablation none --scaffold --allow-tools Write --judge-model sonnet --keep-temp --no-publish -j 4
python3 scripts/check-council.py evals/results/<run>/aggregate-result.json
```

O script lê apenas `blind-council`. Ele falha se menos de três especialistas forem executados, se um deles começar depois que outro já tiver terminado ou se o Counter-Agent não for executado por último, com todas as respostas. Ele não consegue determinar se um prompt foi aprovado com base apenas na opinião da sessão principal.

Uma única execução com falha nesses quatro casos bloqueia uma release, independentemente da média. Cinco aprovações em cinco execuções ainda permitem uma taxa real de falha de até cerca de 45%; portanto, não classifique o resultado como 100% confiável. Os agentes separados também compartilham um único modelo: isso comprova separação de contexto, não confirmação independente.

## Interpretar os resultados

- **Observe a diferença, não apenas a pontuação.** Se um caso passa com e sem o plugin, o plugin não foi a causa da aprovação. Na nossa última execução, isso ocorreu em `key-hire` e `trivial-rewording`.
- **Poucas execuções formam uma amostra pequena.** Uma única mudança de veredito altera a pontuação de um caso em vários pontos. Use pelo menos três execuções por caso antes de comparar versões.
- **Grader marcado como `arm: with-only` não entra na pontuação.** Ele verifica o formato próprio do plugin, como o ledger do Counter-Agent, que uma resposta sem o plugin não pode produzir.
- **Leia as falhas.** O juiz também é um modelo. Na nossa última execução, ele não reconheceu “No, not on these terms” como uma recomendação contrária à assinatura.

## Escrever um grader

Aponte `focus` para `last_message` ou para o arquivo salvo. Com `trace`, o juiz vê apenas as primeiras 12 e as últimas 12 mensagens. Para uma regra sobre o que a resposta não deve fazer, descreva claramente o que é aprovado e o que é reprovado.
