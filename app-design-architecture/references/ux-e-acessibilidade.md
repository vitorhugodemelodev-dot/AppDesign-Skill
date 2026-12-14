# UX, acessibilidade e conteúdo

## Do objetivo à tela

Mapeie ator → gatilho → intenção → passos → resultado → recuperação. Para cada tela registre contexto de entrada, objetivo dominante, ação principal, ações secundárias, dados essenciais, limites, saída e retorno. Permita navegação previsível, desfazer quando adequado e confirmação proporcional ao risco. Não esconda informações críticas em busca de minimalismo.

## Estados obrigatórios, conforme aplicável

- Inicial e vazio: explique benefício e primeiro passo; diferencie ausência legítima de falha.
- Carregando: indique progresso de modo honesto; preserve estabilidade de layout.
- Sucesso: confirme o resultado e ofereça continuação ou desfazer quando útil.
- Erro: diga o que aconteceu, preserve entradas e forneça recuperação; sem culpar o usuário ou expor dados técnicos sensíveis.
- Parcial/offline/permissão negada: indique limites e alternativa possível.
- Dados extremos: texto longo, tradução, número grande, escala ampliada e listas extensas.
- Controles: padrão, hover quando disponível, foco visível, ativo, desabilitado e erro. Não use apenas cor para significado.

## Acessibilidade verificável

- Use HTML semântico e componentes nativos quando adequados; título estruturado, nome acessível para controles e rótulo associado a cada campo. Ícones decorativos devem ser ocultados de tecnologias assistivas.
- Todos os fluxos importantes funcionam por teclado: ordem lógica, foco visível, sem armadilha; diálogos gerenciam foco e retorno. Anuncie mudanças importantes sem spam.
- Alvo usual WCAG 2.2 AA: contraste de texto normal ≥ 4,5:1; texto grande ≥ 3:1; elementos gráficos e indicadores de interface essenciais ≥ 3:1 em relação a cores adjacentes. Exceções e contexto devem ser avaliados pela norma; não alegue conformidade automática apenas por essas razões.
- Considere alvo mínimo WCAG 2.2 de 24×24 CSS px ou exceções aplicáveis; recomendações maiores podem ser úteis em touch. Verifique espaçamento, reflow, zoom e orientação.
- Respeite `prefers-reduced-motion`; permita pausar animação persistente quando necessário. Evite flashes, autoplay de áudio e indicadores exclusivamente animados. Forneça texto alternativo apropriado e legendas para mídia relevante.
- Teste com ferramentas automáticas e manualmente com teclado e, quando possível, leitor de tela. Declare o que não foi testado. Fonte: https://www.w3.org/TR/WCAG22/.

## Interação mobile

Para abas, gestos, painéis, feedback tátil e movimento, defina propósito, alternativa acessível, suporte por plataforma, fallback e evidência. Um gesto complexo deve ter alternativa visível; tátil não pode ser o único sinal. Confira versões e limitações em documentação oficial atual, não em uma demonstração. Detalhe a matriz e os testes em `prototipos-mobile-e-avaliacao.md`.

## Responsividade e conteúdo

Parta do conteúdo e das restrições reais da plataforma. Use layouts fluidos, tamanhos legíveis, segurança para recortes, adaptação de navegação e sem transbordamento. Teste larguras pequenas e grandes, zoom e preferências do usuário. Uma ação deve ter rótulo claro, direto e humano. Erros indicam o próximo passo. Não use culpa, urgência artificial, promessas médicas ou linguagem persuasiva enganosa.

## Design de dados

Mostre unidade, período, escala, origem e atualização quando relevantes; explique indisponibilidade e incerteza. Cor tem significado consistente com legenda e alternativa textual. Evite gráficos enganosos, anéis sem referência ou métricas inventadas. Conselhos sobre saúde/finanças devem ser cautelosos e apropriados ao contexto.
