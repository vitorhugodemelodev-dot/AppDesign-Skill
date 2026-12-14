# Pesquisa, gêneros e direção visual

## Diagnóstico: falta de ponto de vista

Gradiente, emoji, cards e espaço em branco não são defeitos por si só. A interface fica genérica quando esses elementos não servem à mesma intenção. Escolha o efeito inicial desejado (por exemplo: clareza, acolhimento, imersão) e faça um teste de relance: sem explicação prévia, a hierarquia revela o propósito e o próximo passo? Use observações, não um tempo mágico nem uma promessa de faturamento.

## Método de pesquisa em cinco passos

1. **Selecione comparáveis.** Defina categoria, plataforma, mercado, público e tarefa. Se houver fonte confiável de relevância comercial, use-a como critério de amostragem, não de qualidade. Registre recorte, data e se os números são estimados. Sem dados confiáveis, use relevância para a tarefa, não invente ranking. Em geral, 2–4 referências bastam para começar.
2. **Colete telas autênticas.** Compare a mesma etapa da jornada: entrada, ação central, vazio, erro, sucesso e superfícies externas quando acessíveis. Registre origem e plataforma. Diferencie teste direto, captura real, vitrine promocional e tela não observada. Não deduza movimento de uma imagem estática.
3. **Extraia as regras.** Classifique o gênero provável e anote hierarquia, cores e função, família/papéis tipográficos, espaçamento, raios, ícones, movimento, voz e estados. Separe o que observou da interpretação.
4. **Encontre a lacuna.** Distinga convenção útil de repetição sem função. Compare o que todos fazem da mesma forma e procure oportunidades ligadas à tarefa, não diferenças pela diferença. Escreva: “Observamos X no recorte; se mudarmos Y, esperamos Z; vamos testar com W”.
5. **Crie sua linguagem.** Acrescente cor, voz, material ou personagem original conforme o gênero; escolha uma assinatura ligada ao valor do produto. Registre no `DESIGN.md` e leia-o antes de desenhar ou implementar cada tela. Faça cada decisão concreta virar regra, token, componente ou critério de aceite. Não copie marcas, layouts identificáveis, textos ou ativos.

Ficha por observação: **fonte/data/plataforma → tela/estado → evidência → interpretação → manter, mudar ou testar**. Sem acesso, marque “não verificado” e siga com hipóteses; não dependa de fornecedor ou fonte paga.

## Cinco gêneros: comece pela tarefa, não pela categoria

| Gênero | Intenção | Regras de linguagem | Diferenciação | Teste |
|---|---|---|---|---|
| **Discreto (Quiet)** | Resolver rápido: ferramentas, planejamento, finanças, viagens | Fundo neutro, um acento de marca, tipografia conduz a hierarquia, números em destaque e rótulos menores mas legíveis, espaço funcional, pouca decoração | Um momento de assinatura no ponto alto da tarefa, como uma agenda do dia clara ou um status ao vivo | O cotidiano é calmo e a assinatura melhora a leitura ou a ação? |
| **Personagem (Character)** | Incentivar retorno: aprendizado, hábitos, companhia | Formas arredondadas, cores próprias, emoções reconhecíveis e celebração proporcional | Dê função, história e estado que evolui com a ação da pessoa; não o use como enfeite | Se retirar o personagem, perde-se algo do produto? Os controles e a informação continuam acessíveis sem depender dele? |
| **Atmosfera (Atmosphere)** | Mudar o estado de espírito: foco, descanso, humor | Imagem em tela cheia ou 3D quando útil, cor suave/escura, movimento lento, texto conciso e som opcional com função | Um material ou objeto original reaparece na UI, no feedback e na identidade, sem virar decoração repetitiva | A sensação permanece com som desligado e movimento reduzido? |
| **Dados (Data)** | Entender uma situação e decidir: métricas de saúde, treino ou dinheiro | Uma métrica protagonista, cor semântica com rótulo, unidade e contexto; anel/medidor só quando ajuda, números animados sem atrasar a leitura | Explique em linguagem simples o que mudou, por quê quando conhecido e qual é o próximo passo viável | A pessoa interpreta a métrica e sabe o que fazer sem depender só da cor ou de recomendações indevidas? |
| **Expressivo (Loud)** | Expressar e compartilhar gosto: eventos, social, criação | Tipografia marcante, conteúdo da pessoa como protagonista, temas e efeitos selecionáveis, voz expressiva | Personalização que gera algo que a pessoa quer usar ou compartilhar | O tema muda, mas hierarquia, ações, contraste e layout continuam previsíveis? |

Defina um gênero dominante. Use um secundário só em uma superfície ou estado com função definida e tokens coerentes. Uma métrica principal não elimina tabelas úteis; um layout discreto não esconde controles; uma voz expressiva não atrapalha recuperação.

## Da tarefa manual à ação em contexto

Compare três modelos, não uma evolução obrigatória: **painel de registro** (quando histórico e análise são o valor); **ritual guiado por personagem** (quando feedback recorrente transforma uma tarefa repetitiva em cuidado); **superfície ambiente** (quando a pessoa precisa de uma resposta no lugar e na hora em que a tarefa ocorre). O modelo mais apropriado pode ser uma combinação, desde que cada superfície tenha um papel claro. Veja `superficies-e-notificacoes.md` para especificar e testar esse último modelo.

## Saída mínima

“Para [público] que precisa [tarefa], o app usa [gênero] porque [motivo]. Destaca-se por [assinatura] no momento [gatilho], ajudando a [resultado].” Acrescente três regras, três antiexemplos e uma hipótese verificável para o fluxo principal e outra para a assinatura.
