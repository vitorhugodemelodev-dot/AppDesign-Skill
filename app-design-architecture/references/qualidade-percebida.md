# Qualidade percebida: estados, continuidade e recuperação

Um visual polido ajuda na primeira impressão; não demonstra que o produto é confiável ou vale mais. Trate o **teto de comoditização** como heurística: quando a aparência e as funções básicas são fáceis de reproduzir, diferencie-se pela qualidade do uso real. Use convenções familiares quando reduzem esforço; dê identidade própria nas decisões que ajudam na tarefa. Qualidade percebida e disposição a pagar são hipóteses distintas: não presuma impacto em receita, retenção ou conversão sem dados.

## 1. Faça a intenção chegar à interface

Comece pelo fluxo principal, incluindo as saídas não ideais. Em cada transição, responda: **o que acabou de acontecer, o que foi preservado, posso desfazer e o que faço agora?** Não aprove um protótipo só porque o caso ideal funciona ou porque a justificativa descreve comportamentos que não existem na implementação.

| Situação | Comportamento verificável |
|---|---|
| Ação iniciada, lenta ou pendente | Acuse o recebimento; diferencie progresso real de espera indeterminada; permita cancelar quando seguro e impeça disparos duplicados. |
| Entrada insuficiente ou resultado parcial | Explique o critério e a consequência antes que a pessoa perca trabalho; preserve entrada segura e, se houver utilidade, mostre o resultado parcial. Ex.: um teste de áudio breve pode exibir o nível capturado sem registrar uma sessão. |
| Sucesso ou alteração reversível | Confirme o efeito real e mostre o próximo passo. Ofereça desfazer com alvo e prazo claros se houver reversão real; confirme antes de operações irreversíveis de alto impacto. |
| Vazio, offline, limite, erro ou confirmação desconhecida | Diferencie a causa e o status quando conhecidos; explicite o que permanece disponível e dê uma ação segura. Não apresente falta de conexão como ausência de dados. |

Para cada decisão crítica, aponte o estado e a ação na interface, a transição no código/contrato e o teste de aceite. Em protótipo, marque o que é simulado; em implementação, audite o comportamento real, inclusive feedback acessível e foco quando pertinentes.

## 2. Avalie a jornada, não uma coleção de telas

Faça um percurso contínuo, idealmente de até uma hora quando o escopo justificar: primeira visita, uso repetido e retorno depois de fechar ou interromper. Em escopo menor, percorra o fluxo alterado e suas entradas e saídas. Compare pontos distantes durante a tarefa: posição e nomes da navegação, hierarquia de informação, formatos de datas e unidades, rótulos, comportamento de Voltar, filtros e regras de negócio. Trate diferenças intencionais como variantes documentadas em `DESIGN.md`.

Padronize o significado, não só a aparência. Ex.: o limite de exportação deve mostrar `3 de 3 exportações usadas`, explicar o período e informar a data exata de renovação, se conhecida, tanto no editor quanto na conta. Use a mesma regra e origem dos dados; não use uma mensagem genérica nem invente data. Onde não houver renovação, indique a próxima opção real.

Observe hesitações, retornos indevidos, erros, tempo de tarefa e pedidos de ajuda quando mensuráveis; a percepção relatada complementa, não substitui, o comportamento observado. Registre etapa, evidência, impacto e teste de regressão.

## 3. Projete para o pior momento

Priorize prevenir falhas. Quando ocorrerem, a recuperação pode preservar confiança — não conte com o efeito como garantia nem introduza falhas para surpreender. Use sinais recorrentes de suporte, quando disponíveis, para escolher os cenários de maior impacto (dinheiro, perda de trabalho, privacidade, acesso ou prazo).

1. Informe o que aconteceu, o que ainda não se sabe e o impacto confirmado. Não diga que houve ou não cobrança sem verificar.
2. Preserve progresso permitido e ofereça ação contextual de maior utilidade: retomar, corrigir, verificar status, repetir com segurança ou acessar suporte no próprio fluxo. Compartilhe com suporte só o contexto necessário, sem dados sensíveis.
3. Diferencie recusa definitiva de timeout com resultado desconhecido. Numa recusa por saldo confirmada, ofereça verificar saldo ou trocar de meio. Se o status for desconhecido, verifique a operação existente antes de permitir nova tentativa que possa duplicá-la; defina deduplicação com o serviço quando aplicável.
4. Em risco baixo, um fallback opcional pode ser útil ou agradável (ex.: disponibilizar cópia local offline). Só depois de esclarecer o estado e a saída; em cobrança, segurança ou perda de dados, prefira tom calmo e direto.
5. Em ambiente autorizado de teste, simule desconexão no meio da tarefa, lista vazia, falha de integração e resultado desconhecido. Verifique o retorno ao fluxo, a integridade dos dados e a ausência de duplicidade; não provoque falhas em produção nem use dados de usuários ou transações reais.
