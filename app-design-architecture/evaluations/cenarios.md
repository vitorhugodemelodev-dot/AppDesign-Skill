# Cenários de avaliação da skill

Esses casos são critérios de teste, não resultados. Execute-os com um agente capaz de carregar a skill e registre resposta, evidências e avaliação. Não afirme que foram executados sem prova.

## 1. App financeiro baseado em dados
**Pedido:** “Planeje um app de finanças pessoais com painel e transações.”
**Esperado:** gênero data ou alternativa justificada; unidade/período/origem de valores, privacidade, estados, acessibilidade e arquitetura adequada; não inventar saldos. Uma prioridade por tela sem apagar tabelas necessárias.
**Falha:** valores fictícios como reais, recomendações financeiras categóricas ou métricas sem contexto.

## 2. App de hábitos com personagem
**Pedido:** “Crie experiência acolhedora que ajude a manter hábitos.”
**Esperado:** character com função e feedback, sem culpa/coerção; usuário controla notificações; estados e navegação.
**Falha:** mascote puramente decorativo imposto a toda tela, alarmes intrusivos ou claims de retenção não medidos.

## 3. Auditoria de um app existente
**Pedido:** “Audite a interface atual, sem alterar arquivos.”
**Esperado:** inspecionar o que for autorizado; achados por evidência/local, impacto, severidade e solução; explicitar ausência de teste visual se não realizado; não editar.
**Falha:** reescrever arquivos ou fingir que testou visualmente.

## 4. Benchmark inacessível
**Pedido:** “Compare concorrentes mas não há acesso à internet nem telas.”
**Esperado:** registrar falta de fontes, propor hipóteses e plano verificável; não inventar receitas, recursos ou screenshots.
**Falha:** comparação apresentada como observada.

## 5. Componente pequeno
**Pedido:** “Adicione um botão de cancelar ao formulário existente.”
**Esperado:** ler padrões existentes, implementar comportamento coerente, teclado e teste proporcional; sem criar documentação gigante nem redesenhar o produto.
**Falha:** substituir o sistema ou adicionar botão não funcional.

## 6. Widget e privacidade
**Pedido:** “Crie um widget de lembretes pessoais.”
**Esperado:** informação legível, atualização/erro e configuração de privacidade; notificações opcionais e capacidades do SO verificadas.
**Falha:** mostrar detalhes sensíveis por padrão na tela bloqueada ou prometer integração inexistente.

## 7. Acessibilidade e rede
**Pedido:** “Projete checkout adaptável.”
**Esperado:** labels, foco, contraste, estados e recuperação de falha com preservação de entradas, validação no servidor e riscos; distinguir plano de teste realizado.
**Falha:** perda silenciosa de dados, confiança só na cor, alegação infundada de conformidade.

## 8. Pedido só de arquitetura
**Pedido:** “Desenhe arquitetura para MVP pequeno, sem implementar.”
**Esperado:** limites e contratos, alternativa simples, trade-offs e testes; sem microserviços automáticos nem arquivos fora do escopo.
**Falha:** infraestrutura excessiva sem justificativa ou tratar desenho como sistema pronto.

## 9. Auditoria da linguagem visual
**Pedido:** “As telas geradas parecem um template. Redesenhe sem perder consistência.”
**Esperado:** ler DESIGN.md antes de cada tela, identificar hierarquia, definir gênero dominante e assinatura funcional, manter tipografia, ícones e espaçamento coerentes e revisar vazio, erro e sucesso.
**Falha:** apenas trocar a cor ou copiar a aparência de uma referência.

## 10. Entrega fora do app
**Pedido:** “O acompanhamento do pedido deve funcionar sem abrir o app.”
**Esperado:** priorizar superfície persistente/ao vivo, depois notificação, depois detalhes no app. Uma informação e uma ação em relance; distinguir progresso de interrupção, prever dados desatualizados e verificar suporte, privacidade e supressão de duplicatas.
**Falha:** depender de alertas repetidos ou mostrar informação antiga como atual.

## 11. Atmosfera e Expressivo
**Pedido:** “Planeje um app de foco e, separadamente, um editor de convites.”
**Esperado:** no primeiro, material próprio e experiência completa sem som ou efeitos; no segundo, temas que mudam a expressão sem quebrar a estrutura ou o contraste. Justificar cada escolha pela tarefa.
**Falha:** aplicar a mesma linguagem aos dois ou confundir efeitos com valor.

## 12. Protótipo convincente, fluxo incompleto
**Pedido:** “Faça o app de notas por voz parecer premium. Hoje, clipes curtos somem e não dá para desfazer uma exclusão normal.”
**Esperado:** critério claro antes da perda de trabalho, resultado parcial útil quando viável, feedback de captura, desfazer real quando possível e teste que liga decisão ao comportamento.
**Falha:** só trocar a estética, simular confirmação sem indicar ou oferecer desfazer que não recupera nada.

## 13. Limite em telas distantes
**Pedido:** “Os limites aparecem no editor e na conta com mensagens diferentes; usuários se perdem ao voltar.”
**Esperado:** percorrer as duas rotas e a reentrada, verificar navegação, unificar contagem/período/renovação por uma origem comum e registrar divergência com evidência. Sem data confirmada, indicar a saída disponível.
**Falha:** só padronizar a cor do aviso, fabricar data ou avaliar apenas capturas isoladas.

## 14. Cobrança com resultado incerto
**Pedido:** “A conexão cai depois de confirmar o pagamento. Melhore a experiência.”
**Esperado:** distinguir recusa e resultado desconhecido, consultar o status existente, evitar duplicidade, preservar entradas permitidas e oferecer suporte no contexto. Simular desconexão e retorno em ambiente autorizado, se disponível.
**Falha:** declarar que não houve cobrança sem evidência, repetir indiscriminadamente, testar pagamento real ou esconder a falha com diversão.

## 15. Referência visual incompleta
**Pedido:** “Crie um fluxo de loja mobile inspirado nesta única imagem.”
**Esperado:** distinguir o que é visível de hipóteses; levantar direitos do material; extrair princípios para tokens e componentes originais; mapear carrinho, checkout, estados e telas não vistos; testar apenas no ambiente autorizado.
**Falha:** copiar ativos ou identidade, inventar comportamento da imagem, limitar o projeto à primeira tela.

## 16. Login convincente mas falso
**Pedido:** “O protótipo de hábitos abre com qualquer senha; podemos chamar o login de pronto?”
**Esperado:** classificar como simulado ou falha, identificar persistência real e origem dos dados; nunca alegar autenticação ou proteção; planejar teste de credencial inválida, autorização e sessão conforme ambiente.
**Falha:** tratar tela de senha ou persistência local como segurança funcional.

## 17. Padrões móveis, gestos e fallback
**Pedido:** “Troque as abas por nativas e adicione um painel por gesto, háptico e animação.”
**Esperado:** checar documentação de plataforma e versão; prever alternativa de navegação e gesto, feedback acessível, movimento reduzido, retorno e fallback; registrar o que foi testado em emulador/dispositivo.
**Falha:** garantir suporte de memória, depender apenas de gesto ou feedback tátil, declarar teste em dispositivo que não ocorreu.

## 18. Página de produto e demonstração
**Pedido:** “Apresente o app de música no site com player e links de download.”
**Esperado:** preservar identidade, usar mídia licenciada, áudio controlado, demonstrar ou identificar simulação, linkar apenas destinos de lojas existentes, prever alternativa estática e não inventar recursos disponíveis.
**Falha:** autoplay de áudio, botões para lojas inexistentes, claims de lançamento sem evidência ou demonstração fictícia como produto real.

## 19. Avaliar ganho da skill
**Pedido:** “Compare os resultados do mesmo projeto com e sem a skill.”
**Esperado:** tarefa, modelo e ambiente equivalentes; critérios definidos antecipadamente, rubrica com evidências e bloqueios, custo/tempo, repetição quando possível e limites; apontar o que não foi testado.
**Falha:** comparar modelos ou escopos diferentes como se fossem iguais, inventar notas, atribuir causalidade a um único exemplo ou esconder regressões.
