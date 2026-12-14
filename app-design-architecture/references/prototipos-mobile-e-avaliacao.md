# Do conceito ao protótipo verificável

Use este guia para apps móveis, protótipos gerados com assistência de IA e páginas de produto; adapte o rigor à tarefa. Uma demonstração é uma fonte de hipóteses, não uma prova de superioridade de modelo, melhoria de conversão ou prontidão para produção.

## 1. Da referência visual ao sistema

1. Registre objetivo, público, plataforma, tarefa principal e escopo do pedido. Se houver uma imagem ou mascote fornecido, registre origem, licença e permissão de uso; peça alternativa quando os direitos forem incertos. Não copie marca, composição distintiva, textos nem ativos de terceiros.
2. Observe apenas o que a imagem realmente mostra: hierarquia, composição, tipografia, cores, espaçamento, ícones, formas, imagem e proporções. Separe interpretação de evidência; uma imagem estática não comprova fluxo, animação, responsividade ou funcionalidade.
3. Registre lacunas a decidir: navegação, conteúdo extenso, tamanhos de tela, estados de carregamento/erro/vazio, acessibilidade, ações e comportamento. Descreva hipóteses e confirme as críticas com testes quando possível.
4. Traduza os princípios escolhidos em tokens semânticos, componentes reutilizáveis, variantes e regras de conteúdo no `DESIGN.md`; desenvolva assinatura própria ligada à tarefa. Se houver personagem, defina função, estados e alternativa acessível sem depender só da imagem.
5. Aplique ao fluxo inteiro, não apenas à tela da referência. Compare pelo menos duas telas e estados relevantes com o sistema; registre desvios deliberados e como validá-los.

## 2. Interação mobile com propósito

| Recurso | Decisão e verificação |
|---|---|
| Navegação e abas | Escolha padrões familiares à plataforma e à tarefa; preserve rótulos, orientação, retorno e área segura. Componente nativo só quando disponível e adequado; documente alternativa. |
| Toque e gestos | Dê feedback perceptível; ofereça ação visível e acessível equivalente a gesto complexo. Considere tamanho do alvo, conflito com rolagem, cancelamento e fechamento de painéis. |
| Painéis e diálogos | Defina abertura, fechamento, foco, saída sem perda e conteúdo que caiba em telas pequenas, teclado virtual e área segura. |
| Tátil, áudio e animação | Associe o efeito a um evento significativo, nunca como único sinal. Respeite preferências de movimento reduzido e configurações do sistema; áudio só com ação/consentimento apropriado, com controle de pausa. Não dependa de háptico disponível. |
| Compatibilidade | Consulte documentação oficial atual da biblioteca e da plataforma para versão mínima, capacidades e limitações; registre fonte, versão, data e fallback. Não infira compatibilidade ou um efeito visual de uma demonstração. |

Na verificação, diferencie revisão de código, emulador e dispositivo real; registre plataforma, versão, condições, resultado e bloqueios. Não afirme que feedback tátil, leitor de tela, gestos ou desempenho foram testados se não foram.

## 3. Matriz de realidade da funcionalidade

Para cada recurso relevante, anote **recurso/ação | finalidade e promessa ao usuário | interface | dados e origem | comportamento/contrato | persistência | segurança | teste e evidência | estado e pendência**. Estados possíveis: **implementado e verificado no escopo indicado**, **implementado sem verificação**, **simulado**, **planejado/indisponível**. O estado descreve a evidência, não uma garantia de produção.

- Autenticação: nomeie provedor e ambiente, se houver; teste credenciais inválidas, sessão, saída e autorização no servidor quando aplicável. Uma tela que aceita qualquer senha **não é autenticação**. Não grave nem exponha credenciais; em demonstração, identifique o modo simulado de forma visível e bloqueie alegações de proteção real.
- Dados e persistência: identifique dados fixos ou fictícios, escopo da gravação e comportamento ao fechar/reabrir. Um estado local que sobrevive ao reinício não comprova sincronização ou conta real.
- Operações externas: carrinho, compra, pagamento, importação, mídia e links de lojas devem informar o que realmente fazem. Para pagamento use somente ambiente de testes autorizado; sem integração, não execute transação real nem apresente sucesso fictício como real.
- Teste ações e estados negativos relevantes, não só cliques no caminho feliz. Registre ambiente, entradas seguras, comportamento esperado/observado e evidência; se impossível, declare pendência. Desative ou rotule comandos indisponíveis e impeça exposição acidental de dados fictícios como reais.

### Exemplos de aceitação, conforme escopo

- **Comércio:** navegar produto → carrinho → checkout, alterar e remover itens, tratar vazio, preço e disponibilidade consistentes; declarar onde termina a simulação. Para operação real, validar total e estoque no servidor e tratar resultado de pagamento incerto.
- **Hábitos:** onboarding → criar/selecionar → marcar/desmarcar → retornar; verificar persistência prometida e mudança de dia/fuso quando aplicável; se houver login real, credencial inválida deve ser rejeitada. Personagem e animação não podem ocultar estado ou acesso.
- **Música:** tocar/pausar com mídia autorizada, marcar favorito, verificar estado e persistência declarada; temporizador deve explicar término e tratar interrupção. Importação, permissões, áudio em segundo plano e mídia indisponível dependem do escopo e da plataforma; não alegar que funcionam sem teste.

## 4. Site e demonstração do produto

Quando o site fizer parte do pedido, compartilhe identidade, tokens e linguagem com o app sem confundir marketing com implementação. Mostre benefício e fluxo verdadeiro; rotule demonstrações interativas como simuladas e evite manipular dados reais. Use somente links reais e autorizados para lojas; se não publicado, informe indisponibilidade em vez de criar um botão enganoso. Não afirme recursos, preços, disponibilidade ou resultados que não possam ser comprovados.

Áudio, vídeo, efeitos no scroll, movimento de ponteiro e objetos 3D devem acrescentar entendimento, não impedir leitura, foco, navegação por teclado ou touch. Ofereça alternativa estática e movimento reduzido, sem autoplay de áudio; verifique desempenho e carregamento em ambiente disponível. Jogos ou experiências 3D só entram se solicitados ou realmente pertinentes ao produto, com escopo e controles próprios, sem presumir que uma animação demonstrada esteja funcional.

## 5. Aprendizado e avaliação comparativa

Use o protocolo somente quando avaliação comparativa for pedida ou justificar o custo; não trate os cenários abaixo como executados.

1. Antes de gerar, fixe tarefa, escopo, plataforma, modelo e versão, contexto inicial, fontes, dependências, restrições, ambiente, tempo e orçamento. Defina critérios e pesos antes de ver o resultado; registre hipóteses e limitações.
2. Compare execução com a skill e sem ela, com a mesma tarefa e condições, variando apenas a disponibilidade da skill. Documente prompt equivalente, configurações, ferramentas, versões, seeds quando disponíveis e mudanças inevitáveis; use projetos isolados e dados de teste autorizados. Não atribua efeito causal seguro caso as condições difiram.
3. Repita em tarefas distintas e, quando viável, múltiplas execuções. Avaliadores sem acesso à identidade da condição ajudam a reduzir viés; registre quem avaliou e conflitos. Não esconda que o mascaramento falhou.
4. Use uma rubrica por critério: **não aplicável**, **não testado** ou **0 ausente/falhou, 1 parcial demonstrado, 2 demonstrado com evidência**. Não conte itens não testados como falhas nem como sucessos e informe a cobertura. Critérios: jornada central; identidade e consistência; estados e recuperação; acessibilidade; funcionalidade real versus simulação; arquitetura e manutenção; desempenho; clareza de entrega; tempo e custo. Declare o que foi medido, método, ambiente e lacunas. Para tempo/custo registre valor e unidade separadamente; não confunda com nota de qualidade.
5. Cite caminho, comando, captura autorizada ou registro de teste para cada nota; hipóteses e revisão estática não equivalem a teste funcional ou visual. Erros de segurança, perda de dados ou promessas falsas são bloqueios, mesmo com alta nota média. Compare achados e variabilidade, não só um total; relate limites da amostra e conclusões proporcionais.
6. Transforme falhas recorrentes em hipótese de melhoria da skill, novo cenário de regressão, alteração pontual e nova avaliação. Anote também regressões ou custo adicional. Não se autoavalie com dados inventados.
