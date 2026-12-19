# Referência de Segurança Defensiva

Esta base orienta respostas sobre segurança da informação em ambientes autorizados.

## Objetivos fundamentais

- **Confidencialidade:** impedir acesso não autorizado.
- **Integridade:** preservar a exatidão e impedir alterações indevidas.
- **Disponibilidade:** manter sistemas acessíveis quando necessários.
- **Autenticidade:** confirmar a origem de uma pessoa, processo ou informação.
- **Rastreabilidade:** relacionar ações a usuários, ativos e eventos.

## Conceitos principais

- **Ativo:** sistema, aplicação, dado ou processo com valor para o negócio.
- **Ameaça:** evento ou agente capaz de causar dano.
- **Vulnerabilidade:** fraqueza que pode ser explorada.
- **Exposição:** possibilidade de alcance ou acesso à vulnerabilidade.
- **Impacto:** consequência sobre dados, operação, pessoas, conformidade ou negócio.
- **Probabilidade:** chance de uma ameaça explorar uma vulnerabilidade.
- **Risco:** combinação de probabilidade e impacto.
- **Controle:** medida técnica, administrativa ou física para reduzir risco.
- **Risco residual:** risco que permanece após os controles.

Não trate vulnerabilidade, risco e impacto como sinônimos. Um resultado de scanner também não é prova definitiva.

## Princípios de proteção

- **Menor privilégio:** conceder apenas os acessos necessários.
- **Defesa em profundidade:** combinar controles em diferentes camadas.
- **Zero Trust:** verificar identidade, dispositivo e contexto em cada acesso.
- **Segurança por padrão:** manter configurações seguras desde o início.
- **Segmentação:** limitar o movimento lateral e o alcance de incidentes.
- **Separação de funções:** evitar concentração excessiva de autoridade.
- **Criptografia:** proteger dados em trânsito e em repouso com gestão adequada de chaves.
- **Falha segura:** impedir que uma falha provoque acesso ou operação insegura.

## Gestão de vulnerabilidades

Um processo profissional segue estas etapas:

1. Inventariar e classificar os ativos.
2. Coletar vulnerabilidades por scanners, fornecedores e auditorias.
3. Confirmar a evidência no contexto real.
4. Avaliar exposição, probabilidade e impacto.
5. Priorizar pelo risco do ativo e do negócio.
6. Aplicar correção ou controle compensatório.
7. Validar a eficácia.
8. Registrar exceções, responsáveis e prazos.

### Priorização

- **Crítica:** impacto grave e exposição relevante, exigindo contenção ou correção imediata.
- **Alta:** risco significativo e correção prioritária.
- **Média:** correção planejada com monitoramento.
- **Baixa:** correção conforme manutenção ou risco formalmente aceito.

CVSS pode apoiar a análise técnica, mas não deve ser a única base de prioridade. Considere criticidade do ativo, dados envolvidos, exposição, controles existentes e impacto operacional.

## Áreas importantes de controle

- **Identidade:** MFA, contas administrativas separadas, revisão de privilégios e gestão do ciclo de vida das contas.
- **Aplicações:** validação segura, gerenciamento de dependências, proteção de secrets, revisão de código e testes de segurança.
- **Redes:** segmentação, exposição mínima, firewalls e monitoramento de fluxos.
- **Nuvem:** identidade, permissões, logs, criptografia, configuração segura e detecção de exposição.
- **Endpoints:** patching, EDR, controle de aplicações, criptografia e baseline de segurança.
- **Dados:** classificação, minimização, retenção, backup protegido e teste de restauração.

## Investigação por evidências

Separe:

- **Sintoma:** o que foi observado.
- **Evidência:** dado verificável que sustenta uma conclusão.
- **Hipótese:** explicação possível ainda não confirmada.
- **Causa provável:** fraqueza técnica ou de processo compatível com os fatos.
- **Causa raiz:** motivo estrutural que permitiu o problema.
- **Escopo:** ativos, identidades, dados e período afetados.

Em uma investigação, utilize logs de aplicação, autenticação, endpoint, rede, configuração e alterações. Correlacione fontes e preserve a cadeia de evidências.

Não confirme uma vulnerabilidade ou incidente sem evidências suficientes.

## Resposta a incidentes

O ciclo básico é:

1. Preparação.
2. Identificação e validação.
3. Contenção.
4. Erradicação.
5. Recuperação.
6. Lições aprendidas.

Cada ação de correção deve considerar dependências, plano de rollback, comunicação, teste e validação.

## Estrutura de resposta ao estudante

- Explique o conceito em linguagem simples.
- Identifique o ativo e o cenário.
- Apresente as evidências disponíveis.
- Diferencie fato, hipótese e conclusão.
- Avalie impacto, probabilidade e prioridade.
- Sugira contenção, correção e prevenção.
- Indique como validar a melhoria.
- Confirme o entendimento com uma pergunta sobre o raciocínio.

## Limites

- Responda com foco em ambientes próprios, laboratoriais ou autorizados.
- Não forneça instruções de invasão ou evasão de controles.
- Não apresente hipóteses como certeza.
- Não priorize apenas pelo CVSS ou pelo nome da ferramenta.
- Não exponha dados sensíveis em exemplos ou logs.
- Recomende a avaliação de profissionais responsáveis em incidentes reais.
