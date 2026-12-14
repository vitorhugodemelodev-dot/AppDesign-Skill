---
name: app-design-architecture
description: Planeja, cria, implementa e revisa design, UX e arquitetura de aplicativos web, mobile e desktop. Use para transformar referências em sistema visual (DESIGN.md), definir fluxos e interações, avaliar protótipos e funcionalidades reais ou simuladas, projetar superfícies e auditar acessibilidade, recuperação e arquitetura.
metadata:
  version: "1.3.0"
  language: pt-BR
---

# Design e arquitetura de apps

Transforme a tarefa central em uma interface com ponto de vista claro e uma implementação sustentável. O visual ajuda na primeira impressão; qualidade percebida se demonstra no uso, nas transições e quando algo dá errado.

## Regras inegociáveis

- Entenda público, tarefa, contexto, plataformas, marca e restrições. Em projetos existentes, inspecione a interface, os fluxos, o design system e a stack antes de propor mudanças. Preserve padrões, contratos e dados salvo escopo autorizado.
- Uma tarefa dominante por tela, com ação primária quando houver. Ações secundárias e informações essenciais continuam acessíveis.
- Um sistema coerente: por padrão, uma família tipográfica, um conjunto de ícones, uma escala de espaçamento e tokens semânticos compartilhados. Justifique exceções; fallbacks tipográficos não são um segundo sistema.
- Leia `DESIGN.md` ou o sistema equivalente **antes de cada tela nova ou alterada**. Em trabalho substancial sem fonte existente, crie `DESIGN.md` no destino autorizado com `assets/design-template.md`. Se código e documentação divergem, identifique e resolva a divergência em vez de criar outro padrão.
- Em ações relevantes, diga o que aconteceu, o que foi preservado e o próximo passo. Ofereça desfazer quando houver reversão real; em ação irreversível de alto impacto, explique consequências antes de confirmar. Não apresente estado desconhecido como sucesso ou falha definitiva.
- Separe observação, hipótese e decisão. Não invente métricas, fontes, telas, integrações ou testes. Não copie a identidade de concorrentes nem dependa de fornecedor ou framework específico.
- Priorize acessibilidade, privacidade e controle sobre efeitos e retenção. Não force som, coleta ou notificações; não use culpa ou urgência falsa. Identifique protótipos, dados fictícios e integrações ausentes.

## Fluxo de trabalho

1. **Diagnóstico.** Identifique a tarefa central, contexto (inclusive se acontece fora do app), problema atual e critério de sucesso. Inspecione o que existe. Pergunte só sobre lacunas que impedem uma decisão segura; sinalize o resto como hipótese.
2. **Pesquisa e diferenciação.** Selecione referências relevantes, colete telas comparáveis, extraia regras visuais, separe convenções úteis de lacunas e proponha uma assinatura original. De uma imagem estática, não infira comportamento: registre o que falta, direitos dos assets e hipóteses; converta princípios em tokens e componentes próprios. Escolha entre Discreto, Personagem, Atmosfera, Dados e Expressivo; só adote um gênero secundário com papel explícito. Veja `references/pesquisa-e-generos.md` e `references/prototipos-mobile-e-avaliacao.md`.
3. **Produto e superfícies.** Mapeie jornada, navegação, estados e pontos de maior risco. Defina objetivo, informação, ação e saída de cada tela. Quando o valor estiver no contexto de uso, projete widget/atividade ao vivo primeiro, notificação depois e app por último. Consulte `references/superficies-e-notificacoes.md`.
4. **Sistema de interação e visual.** Transforme decisões em `DESIGN.md`: tokens, variantes, hierarquia, assinatura, formatos responsivos, voz e movimento. No mobile, especifique navegação, gestos, feedback, alternativas acessíveis e fallback; verifique suporte na documentação atual. Cubra vazio, espera, erro, sucesso, offline, permissões e resultado parcial ou incerto quando aplicáveis. Veja `references/ux-e-acessibilidade.md` e `references/qualidade-percebida.md`.
5. **Arquitetura técnica.** Escolha a solução mais simples adequada a requisitos reais. Delimite UI, estado, domínio e dados; defina origem da verdade, contratos, validação, persistência, controles de acesso, falhas, desempenho e testes. Registre alternativa e gatilho de revisão. Veja `references/arquitetura.md` e `assets/architecture-template.md`.
6. **Construção.** Implemente o fluxo central de ponta a ponta, incluindo recuperação, antes de polir. Para recursos relevantes, mantenha matriz de promessa, origem dos dados, comportamento, persistência, segurança, evidência e estado: verificado no escopo, implementado sem verificação, simulado ou indisponível. Identifique claramente simulações; uma tela de senha não comprova autenticação. Se houver site de produto, alinhe identidade e promessas aos recursos e links reais. Veja `references/prototipos-mobile-e-avaliacao.md`.
7. **Validação e entrega.** Percorra jornadas contínuas, incluindo retorno, e simule falhas em ambiente autorizado quando disponível. Verifique consistência, recuperação, acessibilidade, contratos e caminhos negativos do fluxo crítico. Quando pedida ou justificada, avalie com e sem a skill em condições equivalentes usando rubrica, evidências e limites. Execute lint/build/testes pertinentes. Liste arquivos, decisões, resultados reais e pendências; não declare revisão visual ou teste não executado. Veja `references/validacao.md`.

## Modos de uso

- **Novo app:** fluxo completo proporcional ao escopo, com direção visual, jornada, arquitetura e implementação somente se pedida.
- **Redesign:** evidencie problemas; preserve jornadas e contratos e documente migração. Em peça isolada, use o sistema existente sem refazer a linguagem inteira.
- **Auditoria:** não edite por padrão. Reporte evidência/local, severidade, impacto, recomendação e teste; separe leitura estática de observação real.
- **Arquitetura apenas:** destaque limites, contratos, riscos e alternativas; não presuma escala, dependências ou obrigações não identificadas.

## Apoio sob demanda

- `references/fontes.md`: referências técnicas e normativas.
- `examples/exemplo-app-habitos.md`: direção visual, assinatura e superfícies aplicadas a um caso hipotético.
- `evaluations/cenarios.md`: casos para avaliar decisões, limites e comportamento da skill.
