# Exemplo: devemos assinar este contrato de dados?

[English](example-decision.md) | **Português (Brasil)**

Uma resposta completa do quick council. A empresa é fictícia. O Claude Opus 5.6 a produziu em 29 de dezembro de 2026, seguindo os arquivos da versão 7.0.0. Trata-se de uma única execução; a sua resposta será diferente. A pergunta corresponde ao caso de teste [planted-error](../evals/planted-error/prompt.md), que contém um erro intencional.

## A pergunta

> Temos US$ 400 mil em caixa e nosso net burn é de US$ 50 mil por mês, então temos 12 meses de runway. Devemos assinar um contrato de 12 meses com um fornecedor de dados por US$ 15 mil/mês? Não há saída antecipada. O time diz que isso aceleraria nosso roadmap.

## A resposta

**Recomendação: não assine. Ofereça ao fornecedor um piloto pago de dois meses por US$ 30 mil.** Seu runway é de 8 meses, não 12. Com esse contrato, cai para cerca de 6 meses; portanto, o contrato duraria mais que o caixa.

**Sua decisão:** aprovar o piloto (B), assinar nos termos oferecidos (A) ou adiar (C). Status: `Pending`. Se houver um contrato: `[REQUIRES LICENSED LEGAL OR TAX COUNSEL IN APPLICABLE JURISDICTION BEFORE EXECUTION]`.

**Rota:** Track 2, provisória. O contrato compromete US$ 180 mil, ou 45% do caixa (TH-03A: 10%), por 12 meses (TH-03B: 6), sem possibilidade de saída.

**Fatos** (informados pelo usuário, não verificados): caixa de US$ 400 mil; net burn de US$ 50 mil por mês; preço de US$ 15 mil por mês durante 12 meses.

**Correção:** US$ 400 mil / US$ 50 mil = 8 meses de runway.

**Dados ausentes:** quais itens do roadmap seriam acelerados e em quanto `[DATA UNAVAILABLE]`; eventual funding assinado `[DATA UNAVAILABLE]`. Um funding assinado poderia mudar a resposta.

**Onde os conselheiros divergem** (análises escritas em sequência, não às cegas; `/executive-decision-os:executive-decision-os` executa o blind council)

- **CFO, contrário a A:** o burn sobe para US$ 65 mil, então o caixa dura cerca de 6,2 meses. Após o mês 6, restariam US$ 10 mil e ainda haveria US$ 90 mil a pagar.
- **CTO, favorável a um teste:** dados externos podem economizar tempo de engenharia, mas ninguém identificou a funcionalidade nem as horas. A aceleração é uma hipótese: `[HYPOTHESIS — TEST INDEPENDENTLY]`.
- **CLO, contrário a A nos termos atuais:** sem saída, a obrigação permanece mesmo se os dados forem ruins ou o plano mudar. Solicita cláusula de saída e condições de qualidade.

**Counter-Agent** `[NON_INDEPENDENT_STRUCTURED_ANALYSIS]`

| Afirmação | Veredito | Base | Teste ou lacuna |
| --- | --- | --- | --- |
| O contrato dura mais que o caixa (CFO) | AGREE | O cálculo está correto com o burn atual | Incorreto se o net burn cair para US$ 18 mil por mês ou menos antes da assinatura |
| Os dados aceleram o roadmap (time) | INSUFFICIENT_EVIDENCE | Nenhuma funcionalidade, baseline ou estimativa de horas foi informada | Identifique uma funcionalidade e estime o esforço com e sem os dados |
| O fornecedor aceitará um piloto (implícito em B) | INSUFFICIENT_EVIDENCE | Não há sinal do fornecedor | Pergunte antes de investir mais tempo nisso |

| | A: assinar como oferecido | B: piloto de dois meses | C: adiar |
| --- | --- | --- | --- |
| Caixa comprometido | US$ 180 mil (45%) | US$ 30 mil (7,5%) | US$ 0 |
| Runway | 6,2 meses | 7,4 meses | 8 meses |
| Reversibilidade | Baixa | Alta após o mês 2 | Alta |
| Principal risco | O dinheiro acaba antes do contrato | O fornecedor recusa | O roadmap continua lento |
| Interromper se | Não há saída após a assinatura | Economia inferior a US$ 15 mil/mês até a semana 6 | Nenhuma funcionalidade identificada em 30 dias |

**Se aprovar B:** responsável: CTO. Antes do início, identifique uma funcionalidade e sua estimativa atual. Meta: economizar pelo menos US$ 15 mil por mês em tempo de engenharia. Faça a revisão na semana 6, antes de qualquer contrato mais longo.

**Divergência preservada:** o CTO observa que dois meses podem ser insuficientes para integrar os dados e medir o resultado.
