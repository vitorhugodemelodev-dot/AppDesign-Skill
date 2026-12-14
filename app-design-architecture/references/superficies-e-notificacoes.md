# Superfícies fora do app: widgets, atividades ao vivo e notificações

## Escolha a superfície pelo contexto

- **Abra o app** quando for preciso comparar, configurar, ler histórico, inserir dados ou confirmar algo sensível. Não force uma superfície reduzida a fazer esse trabalho.
- **Widget persistente** quando uma informação ou ação recorrente compensa ocupar espaço. **Atividade ao vivo** quando um evento em andamento muda e tem fim (ex.: acompanhar uma entrega). **Notificação** quando um fato novo merece interromper ou oferecer uma ação oportuna. Não notifique só para trazer gente de volta.
- Se o valor principal estiver fora do app, desenhe **widget/atividade primeiro, notificação depois, app por último**. Nesse caso, o app pode cuidar principalmente de configurar, recuperar e mostrar detalhes. Verifique capacidades reais da plataforma, inclusive tela inicial, tela bloqueada, ilha dinâmica ou equivalente, conforme o caso.

## Especificação mínima

| Campo | Defina antes de construir |
|---|---|
| Valor em um relance | Uma informação dominante (número com unidade ou estado curto) e no máximo uma ação útil. Em teste rápido, a pessoa deve entender o que está acontecendo e o próximo passo sem abrir o app. |
| Contratos | Fonte de verdade, carimbo da atualização, regra de dado obsoleto, atualização real permitida pela plataforma e expiração. Fallback para indisponibilidade, offline, autenticação expirada e permissão negada. |
| Ação | Destino e contexto preservados; retorno previsível; operações críticas confirmadas no ambiente adequado, sem duplicar efeitos. |
| Privacidade e controle | Minimize dados visíveis, sobretudo na tela bloqueada. Permita desativar, ajustar tipo/frequência e ocultar conteúdo. Sem permissão, o fluxo principal continua disponível. |
| Estados | Especifique normal, sem dados, desatualizado, finalizado e indisponível. Não mostre valor antigo como atual nem prometa tempo real sem suporte. |

## Notificações: específicas, oportunas e humanas

Defina **evento → condição relevante → janela local → deduplicação → texto → ação → expiração**. Suprima se a pessoa já resolveu a tarefa, o evento perdeu validade ou a configuração não permite. Respeite horários silenciosos e evite repetição; considere reduzir ou parar avisos sem utilidade em vez de intensificá-los. Humor e personalidade só quando preservam clareza e não fazem a pessoa se sentir culpada. Prefira progresso passivo durante um evento a vários alertas redundantes.

- Genérico: “Não esqueça de registrar hoje.” Contextual, sob opção da pessoa: “Você marcou este horário como pausa. Quer começar uma pausa de 5 minutos?”
- Sem utilidade: “Abra o app agora!” Status útil: “Seu pedido saiu para entrega. Acompanhar pedido.” Exiba detalhes só onde a privacidade permitir.

## Aceite

Teste leitura em um relance, diferentes tamanhos/entradas, atualização atrasada, duplicata, ação já concluída, sistema sem suporte, fuso/horário silencioso e notificação negada. Valide em dispositivo ou declare a verificação pendente. Meça utilidade (compreensão, conclusão ou tempo poupado) e atrito (dispensas e desativações), sem tratar abertura como único sucesso nem coletar telemetria desnecessária.
