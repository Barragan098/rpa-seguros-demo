# Seguranca e confidencialidade

Este repositório e uma demonstracao publica. Ele foi desenhado para nao expor informacoes de empresas, clientes ou sistemas reais.

## O que foi removido por seguranca

- URLs reais de portais.
- Credenciais, tokens, service accounts e arquivos `.env`.
- Seletores especificos de sistemas privados.
- Planilhas, logs, prints e outputs reais.
- Nomes de clientes, CPFs, CNPJs, e-mails, telefones e apolices reais.
- Regras internas que possam revelar operacao de uma empresa.

## O que foi mantido

- Arquitetura de um RPA profissional.
- Separacao de responsabilidades no codigo.
- Automacao web com Playwright.
- Regras de decisao testaveis.
- Dados sinteticos para demonstracao.

## Checklist antes de publicar

```powershell
git status --ignored -sb
git diff --cached --name-only
python -m unittest discover -s tests
```

Nunca use `git add -A` em uma pasta com arquivos reais de cliente sem revisar o que sera commitado.
