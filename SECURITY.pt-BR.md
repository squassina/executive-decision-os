# Segurança

[English](SECURITY.md) | **Português (Brasil)**

## Como reportar um problema

Use o [reporte privado de vulnerabilidades](https://github.com/squassina/executive-decision-os/security/advisories/new). Não abra uma issue pública. Apenas a versão mais recente recebe correções.

## O que este plugin pode acessar

O plugin é composto por texto: instruções, referências e casos de teste. Não possui servidor, hooks ou telemetria. O Claude Code lê seus arquivos de acordo com as permissões concedidas e envia o conteúdo lido ao provedor de modelo que você utiliza.

## Dados da sua empresa

- Registros de decisão e contexto da empresa são salvos como arquivos de texto simples em `executive-decisions/`, e somente após sua aprovação. Adicione essa pasta ao `.gitignore`.
- As instruções orientam o Claude a omitir credenciais, identificadores pessoais e salários nominais. Isso é uma instrução, não uma barreira de segurança: não cole informações que você não pode compartilhar.
