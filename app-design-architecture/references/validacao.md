# Validação e critérios de aceite

## Checklist contextual

- [ ] Problema, usuário e tarefa principal estão claros; suposições foram sinalizadas.
- [ ] Gênero dominante tem justificativa, assinatura própria e aplicação consistente.
- [ ] Fontes e telas comparáveis foram citadas se efetivamente consultadas; lacunas não foram inventadas.
- [ ] DESIGN.md ou sistema existente orienta cores semânticas, tipo, espaçamento, componentes, estados, movimento e voz.
- [ ] Fluxo principal alcança resultado; cada tela prioriza uma tarefa sem esconder contexto.
- [ ] Vazio, carregamento, erro, sucesso, permissão, offline e dados extensos foram tratados quando aplicáveis.
- [ ] Navegação, foco, teclado, rótulos, contraste e alternativa textual foram considerados. Informar ferramentas e testes realmente executados; não declarar conformidade WCAG sem auditoria suficiente.
- [ ] Layout e conteúdo contemplam tamanho de tela, zoom e redução de movimento; distinguir projeto de verificação real.
- [ ] Botões e links cumprem o que prometem, ou têm indisponibilidade explícita; demonstração e dados fictícios estão identificados.
- [ ] Dados e erros de fontes reais não são fabricados. Contratos, autenticação, privacidade e mitigação de risco são adequados.
- [ ] Build, lint, testes automatizados e/ou testes manuais disponíveis foram executados; resultados e bloqueios foram registrados literalmente.
- [ ] Revisão visual foi realizada apenas quando autorizada; caso não tenha ocorrido, registre pendência.
- [ ] Entrega lista arquivos, decisões, testes reais, limitações e próximos passos relevantes.

## Revisão de direção visual

1. Mostre tela e contexto breve sem explicar o design: a pessoa identifica tarefa, informação dominante e ação? Registre o que ela identificou e o que confundiu; não trate o teste como medição científica.
2. Compare duas ou mais telas/estados à luz do DESIGN.md. Procure ícones misturados, escalas paralelas, acentos sem significado e movimentos sem função. Registre arquivo/componente e exceção justificada.
3. Teste assinatura no momento real, não apenas na tela ideal. Por exemplo, compare se a linha do tempo ajuda a achar o próximo compromisso com e sem o elemento destacado.
4. Teste vazio, erro e vitória em contexto. Para superfícies externas, verifique leitura em relance, privacidade, estado obsoleto e não duplicação de avisos. Se não houver implementação ou dispositivo, marque a checagem como pendente.

## Qualidade no uso e sob falha

1. Compare decisão, interface e comportamento real: ação reconhecida, andamento, resultado confirmado ou desconhecido, reversão quando disponível e saída clara. Registre o que está implementado, simulado ou ausente.
2. Percorra o fluxo de ponta a ponta, incluindo reentrada e passagem entre telas distantes. Registre desvios de navegação, rótulos ou regras com local, impacto e resultado observado, não só impressão subjetiva.
3. No ambiente de teste autorizado, exercite os estados de maior risco, como queda de rede durante envio, resultado parcial, lista vazia e resposta indisponível após uma operação crítica. Confira que entradas permitidas sobrevivem, operações não são duplicadas, os retornos são acessíveis e o suporte aparece no ponto certo. Sem ambiente, deixe o cenário como não executado.

## Teste do protótipo e aprendizado

- Para cada recurso relevante, confronte a promessa com comportamento, origem de dados, persistência, segurança e evidência. Classifique como verificado no escopo, implementado sem verificação, simulado ou indisponível. Uma senha incorreta aceita não demonstra autenticação.
- Exercite uma jornada central, um caminho alternativo e estados negativos proporcionais ao risco; registre ambiente, entradas, resultado esperado/observado e limitações. Confira reentrada quando houver promessa de persistência. Não execute cobrança real.
- Quando houver mobile ou site de apresentação no escopo, verifique recursos de plataforma, fallback, acessibilidade, consistência da marca e se links e promessas são reais. Revisão visual e testes em dispositivo exigem autorização e ambiente; marque ausência como pendência.
- Para comparar com e sem a skill, siga o protocolo controlado e a rubrica em `prototipos-mobile-e-avaliacao.md`: condições equivalentes, evidências, repetição quando possível, custos e limitações. Não confunda ausência de teste com reprovação observada ou com sucesso.

## Auditoria

Para cada achado registre: severidade (crítica/alta/média/baixa), localização exata, observação reproduzível, impacto no usuário, recomendação e como validar correção. Não invente números de ocorrência. Priorize primeiro bloqueios, segurança, perda de dados e acessibilidade, depois hierarquia e refinamento visual. Separe achados observados de hipóteses e inclua escopo de inspeção.

## Critérios de aceite exemplares

- Dado que não há itens, quando abrir a lista, então o usuário vê a razão e uma ação para criar o primeiro item.
- Dado erro de rede durante envio, então os dados digitados são preservados e o usuário recebe opção de tentar novamente.
- Dado navegação por teclado, então o fluxo principal é operável com foco visível e ordem lógica.
- Dado redução de movimento solicitada, então a animação não essencial é reduzida ou removida.
- Dado dados reais ausentes, então a interface explica a indisponibilidade em vez de inventar valores.
