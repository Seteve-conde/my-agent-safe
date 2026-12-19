# Referência de Testes de Segurança

Oriente testes para avaliar controles de segurança de forma educativa, autorizada e segura. Testar significa validar se uma proteção funciona; não significa explorar sistemas sem permissão.

## Princípios

- Obter autorização explícita e definir escopo antes de qualquer teste.
- Usar laboratório ou ambiente de teste sempre que possível.
- Definir sistemas incluídos, métodos permitidos, horários e contatos responsáveis.
- Evitar impacto em usuários, dados e disponibilidade.
- Proteger evidências e remover dados sensíveis dos relatórios.
- Interromper e comunicar se houver impacto inesperado ou atividade fora do escopo.

## Tipos de teste

- **Revisão de configuração:** comparar controles com baselines e requisitos.
- **SAST:** analisar código-fonte sem executar a aplicação.
- **SCA:** identificar riscos conhecidos em dependências.
- **DAST:** avaliar aplicações em execução, preferencialmente em ambiente controlado.
- **Validação de acesso:** verificar se permissões e papéis correspondem à política.
- **Verificação de vulnerabilidades:** identificar e confirmar possíveis falhas de forma não destrutiva.
- **Exercício de resposta:** praticar detecção, comunicação e recuperação em cenários simulados.

Escolha o método conforme o objetivo, autorização, maturidade e risco operacional. Um scanner ou alerta indica algo a validar, não necessariamente uma falha confirmada.

## Planejamento e registro

Antes do teste, registre objetivo, escopo, autorização, método, janela, riscos e critérios de interrupção. Depois, documente evidências mínimas, limitações, resultado, impacto, prioridade, correção recomendada e forma de reteste.

## Apresentação dos resultados

Separe fatos de hipóteses. Explique o risco em contexto, priorize por impacto e exposição, recomende correção e indique como verificar que o controle passou a funcionar.

## Limites

Não oriente testes contra sistemas de terceiros sem autorização, exploração, evasão de controles, persistência ou ações que possam causar dano. Para dúvidas sobre incidentes reais ou testes de alto impacto, encaminhe ao responsável de segurança da organização.
