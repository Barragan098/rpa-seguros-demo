# RPA Seguros Demo

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-demo%20automation-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![Portfolio](https://img.shields.io/badge/Portfolio-data%20safe-111827?style=for-the-badge)

Projeto demonstrativo de RPA para rotinas de corretoras de seguros. A automacao le uma base CSV sintetica, consulta portais HTML locais e gera uma saida consolidada com status de renovacao ou cancelamento.

Este repositório foi criado para portfolio: nao contem URLs reais, credenciais, dados de clientes, numeros de apolice reais, seletores proprietarios ou mapeamentos de sistemas privados.

## O que o demo mostra

- Estrutura limpa de projeto Python.
- Automacao web com Playwright em portais simulados.
- Separacao entre leitura de dados, regra de negocio e automacao de tela.
- Modo `dry-run` para validar o fluxo sem gravar resultado.
- Dados sinteticos seguros para compartilhar em curriculo, GitHub e entrevistas.
- Documentacao explicando os cuidados de confidencialidade.

## Fluxo

```mermaid
flowchart LR
    A["CSV sintetico"] --> B["Runner do RPA"]
    B --> C["Portal de cotacoes demo"]
    B --> D["Portal de cancelamentos demo"]
    C --> E["Regra de decisao"]
    D --> E
    E --> F["CSV de resultado"]
```

## Estrutura

```text
.
|-- main.py
|-- requirements.txt
|-- data/
|   `-- policies_demo.csv
|-- demo_portal/
|   |-- quotes.html
|   `-- cancellations.html
|-- src/rpa_seguros_demo/
|   |-- automation.py
|   |-- cli.py
|   |-- config.py
|   |-- data_store.py
|   |-- models.py
|   |-- rules.py
|   `-- runner.py
|-- docs/
|   |-- curriculo.md
|   `-- seguranca.md
`-- tests/
```

## Como rodar

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
python main.py
```

Opcionalmente, instale como pacote local:

```powershell
pip install -e .
rpa-seguros-demo --dry-run --limit 3
```

Para acompanhar o navegador:

```powershell
python main.py --show-browser
```

Para testar sem gerar arquivo de resultado:

```powershell
python main.py --dry-run --limit 3
```

O resultado padrao e gerado em:

```text
data/results_demo.csv
```

## Exemplo de resultado

```text
policy_number,status,source,new_policy_number,notes
DEMO-2026-0001,renewed,quotes_demo,DEMO-REN-9001,Renovacao localizada no portal demo
DEMO-2026-0002,cancelled,cancellations_demo,,Cancelamento confirmado no portal demo
```

## Uso em curriculo

Consulte [`docs/curriculo.md`](docs/curriculo.md) para um texto pronto e honesto para LinkedIn, curriculo ou entrevista tecnica.

## Confidencialidade

Este projeto e uma versao demonstrativa. A implementacao real de qualquer cliente/empresa deve permanecer privada e sem credenciais versionadas. Veja [`docs/seguranca.md`](docs/seguranca.md).
