# DESIGN — [Nome do produto]

> Modelo preenchível: substitua os campos. Distinguir observação, hipótese e decisão; use apenas valores e evidências reais.

## Contexto e objetivo
- Público e situação:
- Problema / tarefa principal:
- Plataformas, restrições e requisitos existentes:
- Objetivo verificável e hipóteses pendentes:

## Referências e direção
- Referências: fonte/data/plataforma | tela/estado | evidência | interpretação | manter/mudar/testar:
- Convenções úteis / lacuna / hipótese / forma de testar:
- Gênero dominante / secundário, justificativa e limites:
- Assinatura: gatilho → resposta original → benefício → evidência de sucesso:
- Três princípios / três antiexemplos / impressão desejada em um relance:
- Arquivo ou módulo de tokens na implementação e como manter sincronizado com este documento:
- Referência visual/mascote: direitos, observações e lacunas não visíveis; regras derivadas e identidade original:

## Arquitetura de informação e fluxos
- Entidades e navegação:
- Fluxo principal (entrada → ação → resultado):
- Telas: nome | objetivo | ação principal | saídas:
- Jornada entre sessões: primeira visita → uso recorrente → retorno após interrupção; o que deve permanecer previsível:
- Matriz de estados críticos: etapa e gatilho | status confirmado ou incerto | feedback e foco | dados preservados | desfazer/alternativa | próxima ação | contrato e teste:
- Piores momentos: impacto | prevenção | retomada segura ou suporte contextual | como verificar:
- Padrões entre telas: navegação, termos, contagens, períodos/datas e fonte comum dos dados; variantes intencionais:
- Matriz de funcionalidades: recurso/promessa | interface | dados/origem | comportamento/contrato | persistência | segurança | teste/evidência | estado e pendência (verificado no escopo, implementado sem verificação, simulado, indisponível):
- Interações de plataforma: elemento/ação | propósito | alternativa acessível | suporte documentado e versão | fallback | teste/dispositivo:
- Site de apresentação, se houver: identidade compartilhada | demonstração/limitações | links e promessas verificados:

## Tokens visuais
- Cores semânticas: fundo, superfície, texto, texto secundário, marca, borda, foco, sucesso, alerta, erro; inclua valores e pares de contraste verificados.
- Tipografia: família, fallbacks, tamanhos, peso, altura de linha e papéis.
- Espaçamento: escala e aplicação; layout e limites de largura.
- Formas: raio, borda, elevação e ícones.
- Interação: estados e foco; movimento, durações/easing e fallback de redução.
- Modo escuro ou outros temas, apenas se necessário.

## Componentes e estados
Para cada componente: função, anatomia, variantes, propriedades, estados, teclado, acessibilidade e responsividade. Cubra vazio, carregamento, erro, sucesso, parcial/offline e conteúdo longo conforme aplicável.

## Voz e superfícies
- Tom e exemplos de instrução, erro e confirmação:
- Superfície prioritária (app, widget ou atividade ao vivo) e justificativa:
- Widget/atividade: informação e ação em relance, atualização, expiração, fallback, capacidade de plataforma e privacidade:
- Notificação: evento, relevância, janela local, deduplicação, texto, ação, expiração, consentimento e desligamento:

## Verificação e registro
- Contrastes, entrada por teclado, reflow, zoom, leitor de tela e movimento reduzido: método, resultado e pendências.
- Decisões e trade-offs:
- Fontes dos assets e licença:
- Próximos testes:
