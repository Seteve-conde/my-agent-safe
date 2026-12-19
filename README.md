# DIO Agent — Segurança Defensiva

Agente educacional complementar ao DIO-Agent que ensina fundamentos de segurança defensiva, análise de vulnerabilidades e testes de segurança autorizados. O projeto combina uma persona de professor, skills especializadas e exemplos locais para ajudar o estudante a entender riscos, interpretar evidências e validar melhorias com responsabilidade.

> **Descrição sugerida para o campo “About” do GitHub:** Agente educacional em português para aprender segurança defensiva, análise de vulnerabilidades e testes autorizados, com orientação passo a passo e exemplo de testes locais de login.

## O que o agente ensina

- **Análise de vulnerabilidades:** entender contexto, evidências, impacto e prioridade, e propor correções.
- **Testes de segurança:** definir objetivo e escopo, escolher métodos adequados e interpretar resultados.
- **Aprendizado guiado:** explicar conceitos com clareza e confirmar o entendimento do estudante.
- **Uso responsável:** priorizar laboratórios e ambientes autorizados, sem incentivar testes que causem danos.

As instruções de comportamento ficam em [AGENTS.md](AGENTS.md) e [persona.md](agent/persona.md). As skills detalhadas estão em [vulnerability-analisis](skills/vulnerability-analisis/SKILL.md) e [test-analisis](skills/test-analisis/SKILL.md).

## Exemplo: teste local de login

O arquivo [agent/test.py](agent/test.py) contém testes automatizados para o login implementado em [agent/app.py](agent/app.py). Eles verificam autenticação válida, negação de credenciais inválidas, resposta consistente para usuário inexistente, rejeição de uma entrada semelhante a SQL injection e armazenamento da senha com hash.

Execute na raiz do projeto:

```bash
python agent/test.py
```

Os testes usam um banco SQLite temporário e não enviam requisições a serviços externos. São exemplos educacionais de verificações específicas; não substituem uma avaliação completa de segurança.

## Visão da implementação

### Persona do agente

A persona orienta o agente a ensinar testes de segurança com foco em autorização, escopo e validação segura.

<img src="docs/images/security-testing/persona.png" alt="Trecho da persona do agente sobre testes de segurança" width="900">

### Resumo da skill

O README da skill apresenta seu objetivo e o fluxo de aprendizagem.

<img src="docs/images/security-testing/readme-test-skill.png" alt="README da skill de testes de segurança" width="900">

### Processo e limites da skill

A skill detalha como entender o objetivo, confirmar o contexto, planejar com segurança, interpretar evidências e verificar o aprendizado.

<img src="docs/images/security-testing/security-testing-skill.png" alt="Skill de testes de segurança e seu processo" width="900">

### Testes automatizados do login

O exemplo Python exercita o login local usando um banco de teste isolado.

<img src="docs/images/security-testing/login-test-code.png" alt="Código Python dos testes locais de segurança do login" width="900">

## Estrutura relacionada

```text
AGENTS.md
README.md
agent/
├── app.py
├── persona.md
├── test.py
└── knowledge/
    ├── security-target.md
    └── security-test.md
docs/
└── images/
    └── security-testing/
        ├── persona.png
        ├── readme-test-skill.png
        ├── security-testing-skill.png
        └── login-test-code.png
skills/
├── test-analisis/
│   ├── README.md
│   └── SKILL.md
└── vulnerability-analisis/
    ├── README.md
    └── SKILL.md
```

## Uso responsável

As orientações de testes práticos pressupõem autorização explícita e escopo definido. Prefira ambientes de laboratório ou teste. O exemplo de login valida apenas o código local deste projeto e não deve ser interpretado como autorização para testar outros sistemas.
