# Exemplo hipotético: app de hábitos

Este exemplo é fictício: não representa pesquisa, métricas ou testes reais.

## Briefing
Pessoa deseja manter um pequeno hábito sem sentir pressão. Plataforma: celular. Fluxo: escolher hábito → ver ação do dia → registrar → confirmar. Acesso e identidade são decisões ainda não definidas.

## Direção
Gênero principal **character** pelo contexto de retorno frequente, com elementos **quiet** na navegação e nas informações. Um pequeno jardim original muda ao registrar hábitos; ele comunica progresso, mas não ameaça morrer nem culpa a pessoa quando ela pausa. Sua função é dar retorno legível, sem ser necessário para usar controles acessíveis.

- Princípios: ação clara, gentileza, progresso compreensível.
- Evitar: streak punitiva, notificações intrusivas, cor como único indicador.
- Hipóteses a verificar: jardim aumenta compreensão do progresso; confirmação sem culpa melhora percepção de controle. Nenhuma delas é um resultado comprovado.

## Telas e estados
- Início: ver próximo hábito; ação primária “Marcar como feito”; secundária “Ver hábitos”. Vazio oferece criar hábito; carregando informa atividade; erro preserva ação e permite repetir se seguro; sucesso oferece desfazer.
- Novo hábito: nome, frequência e confirmação com rótulos e validação; cancelar volta sem perda inesperada.
- Histórico: dados com datas e texto; alternativa ao jardim visual.
- Assinatura: registrar → broto ganha uma folha → confirmação “Hábito registrado. Desfazer”. Com movimento reduzido, a folha aparece sem transição; o texto continua informando o resultado.
- Widget opcional: “1 de 2 hábitos hoje” e ação “Ver próximo”; se desatualizado, “Abra para atualizar”. Na tela bloqueada, não mostrar nomes de hábitos por padrão. Se o caso de uso tornar o widget a superfície principal, desenhá-lo antes da tela de detalhes.
- Notificações: apenas com opção explícita, em horário escolhido. Exemplo: “Sua pausa de 5 minutos está programada para agora. Começar” se a pessoa tiver habilitado esse conteúdo e a ação ainda fizer sentido. Suprimir se a pausa já foi registrada; permitir desativar no app.

## Exemplo técnico, não prescrição
Começar com módulos de apresentação, regras de hábito e repositório; escolher persistência local ou sincronização após conhecer requisitos. Definir integridade e recuperação antes de incluir backend. Testar registro, desfazer e erro; verificar teclado/leitor de tela quando implementação existir. Tokens e cores só serão definidos após contexto de marca e validação de contraste.
