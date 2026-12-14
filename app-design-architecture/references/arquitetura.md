# Arquitetura de produto e software

## Arquitetura da informação

Liste entidades, tarefas, prioridade, estrutura de navegação, mapa de telas e estados. Desenhe o fluxo principal e caminhos de recuperação. Garanta que o nome da área corresponda à tarefa, que seja possível voltar e que ações críticas tenham contexto. Apresente mapa em texto ou diagrama simples se ajudar.

## Opções técnicas

Inspecione a stack e reutilize-a. Escolha uma arquitetura proporcional a requisitos e equipe; um monólito modular pode ser preferível a serviços distribuídos. Registre contexto, decisão, alternativas, consequências e gatilho de revisão. Não adote bibliotecas ou serviços por padrão.

Separe responsabilidades sem camadas vazias:
1. **Apresentação:** telas, navegação, componentes acessíveis e tokens; não concentre regras de negócio em handlers.
2. **Estado e aplicação:** estado local quando basta; estado compartilhado ou remoto quando necessário; modele carregamento, atualização, erro e dados obsoletos.
3. **Domínio:** entidades, regras e validações independentes de detalhes de interface quando viável.
4. **Dados e infraestrutura:** contratos de API/repositórios, persistência, rede, cache, serviços externos e erros traduzidos de forma segura.

A direção das dependências deve favorecer regras de domínio estáveis. Não duplique dados sem política de sincronização. Para apps existentes, preserve contratos públicos e evolua incrementalmente.

## Contratos e operação

- Documente entidades, identificadores, invariantes, validação, unidades e relações. Defina origem da verdade e ciclo de vida dos dados.
- Para cada operação crítica: entrada, saída, autenticação/autorização, validação no servidor, erros, timeout, idempotência quando aplicável, retry seguro e estado offline/conflito conforme contexto.
- Só colete dados necessários, restrinja acesso, proteja segredos no servidor, defina retenção/exclusão e evite expor PII em logs. Explique exigências regulatórias como riscos a validar, não como parecer jurídico.
- Inclua rastreabilidade útil sem dados sensíveis, tratamento de falhas, migrações/backup quando houver dados persistentes e rollback conforme necessidade.
- Faça orçamento de desempenho adequado à plataforma e mensure antes de alegar melhoria. Considere rede lenta, tamanho de bundle, renderização e recursos de dispositivos.

## Contrato de recuperação

Nas operações críticas, modele estados distinguíveis: não iniciado, pendente, confirmado, falha definitiva e resultado desconhecido, conforme o domínio. Um timeout não determina o resultado. Quando o serviço aceitar, use uma chave de idempotência por operação lógica e consulte o status pela mesma referência antes de liberar tentativa que possa duplicar o efeito. Preserve rascunhos apenas onde for permitido; não persista segredos ou dados sensíveis desnecessários. Teste retorno após fechar, recarregar ou perder a rede, sem inventar confirmação nem perder o progresso recuperável. Use a mesma regra e fonte para limites, períodos e renovação em todas as telas. Veja `qualidade-percebida.md` para critérios de interação.

## Contratos para widgets, atividades e notificações

Não duplique regras de domínio em cada superfície. Modele um estado compacto derivado da fonte de verdade, com versão, hora de atualização e validade. Trate eventos repetidos ou fora de ordem, encerramento da atividade, revogação de acesso e destino da ação sem sessão válida. Prefira integração nativa e atualização compatível com limites reais da plataforma. Não mantenha informações pessoais em cache quando não necessárias. Consulte `superficies-e-notificacoes.md` para critérios de produto e aceite.

## Funcionalidades reais e simuladas

Mantenha, proporcional ao escopo, a matriz de realidade definida em `prototipos-mobile-e-avaliacao.md`: promessa, origem de dados, comportamento, persistência, segurança, teste e estado. Isole dados fictícios e serviços simulados; diferencie persistência local de sincronização. Autenticação aparente não protege recursos: somente declare autenticação real quando o contrato e a verificação corresponderem ao ambiente. Operações externas requerem integrações apropriadas, ambientes autorizados e tratamento de falhas; não forneça uma ação fictícia como operação real.

## Testes por risco

Priorize testes unitários para regras e validação; integração para fronteiras de dados; fluxo ponta a ponta para jornadas essenciais quando a infraestrutura permitir. Inclua testes de acessibilidade e casos de erro. Defina ambiente e dados de teste; mocks não são prova de integração real. Registre execução real e pendências.
