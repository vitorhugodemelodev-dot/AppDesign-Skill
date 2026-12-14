# AppDesign-Skill

**Idioma deste README: Português do Brasil (pt-BR).** · [English README](README.md)

Skill reutilizável para design, UX e arquitetura de aplicativos. Ajuda a transformar pesquisa de categoria em uma linguagem visual própria e a aplicá-la a fluxos, componentes e superfícies fora do app.

## Instalação em um comando

Baixe e extraia o ZIP do GitHub ou clone o repositório. Abra o terminal na raiz do download, onde está a pasta `app-design-architecture/`, e execute **apenas o comando do destino escolhido**. Use os destinos de projeto se essa raiz for também o projeto onde o agente vai trabalhar. Se o projeto de destino estiver em outra pasta, substitua o caminho `./app-design-architecture` pelo caminho absoluto da pasta baixada (entre aspas) e rode o comando na raiz do projeto de destino.

### macOS, Linux ou Git Bash

```bash
# Codex — somente neste projeto
mkdir -p .agents/skills && cp -R ./app-design-architecture .agents/skills/

# Claude Code — somente neste projeto
mkdir -p .claude/skills && cp -R ./app-design-architecture .claude/skills/

# Claude Code — para seu usuário, em todos os projetos
mkdir -p ~/.claude/skills && cp -R ./app-design-architecture ~/.claude/skills/
```

### Windows PowerShell

```powershell
# Codex — somente neste projeto
New-Item -ItemType Directory -Force .agents/skills -ErrorAction Stop | Out-Null; Copy-Item -LiteralPath ./app-design-architecture -Destination .agents/skills -Recurse -Force

# Claude Code — somente neste projeto
New-Item -ItemType Directory -Force .claude/skills -ErrorAction Stop | Out-Null; Copy-Item -LiteralPath ./app-design-architecture -Destination .claude/skills -Recurse -Force

# Claude Code — para seu usuário, em todos os projetos
New-Item -ItemType Directory -Force "$HOME/.claude/skills" -ErrorAction Stop | Out-Null; Copy-Item -LiteralPath ./app-design-architecture -Destination "$HOME/.claude/skills" -Recurse -Force
```

Copie a pasta inteira, não só o `SKILL.md`. O arquivo deve ficar em `<destino>/app-design-architecture/SKILL.md`. Se a skill já estiver instalada, os comandos podem sobrescrever arquivos de mesmo nome. Para outros agentes, consulte a documentação da plataforma para saber onde ela procura skills.

## Como usar

Abra o agente na raiz do projeto de destino e peça para usar `app-design-architecture`. Informe o objetivo, o público e a plataforma. Exemplo:

> Use a skill `app-design-architecture` para desenhar o fluxo principal de um app móvel de finanças pessoais para iniciantes. Proponha a linguagem visual, os estados das telas e a arquitetura inicial.

Este README está em português do Brasil (pt-BR). A [versão em inglês do README](README.md) e o conteúdo da skill estão em inglês (`metadata.language: en`).

## Estrutura

```text
app-design-architecture/
  SKILL.md                     # instruções principais
  references/                  # pesquisa, UX, arquitetura, validação e fontes
  assets/                      # modelos de DESIGN e arquitetura
  examples/                    # exemplo hipotético
  evaluations/                 # cenários de avaliação
  scripts/validate_skill.py    # checagem estrutural local
```

Para validar a estrutura, rode `python app-design-architecture/scripts/validate_skill.py` na raiz do repositório. O script verifica a estrutura e as referências locais; não avalia a qualidade visual nem a conformidade completa com requisitos de acessibilidade.

**Versão 1.3.0:** acrescenta o guia [protótipos mobile e avaliação](app-design-architecture/references/mobile-prototypes-and-evaluation.md): referências visuais, interações por plataforma, matriz de recursos reais e simulados, páginas de produto e avaliação comparativa com evidências. Mantém [qualidade percebida](app-design-architecture/references/perceived-quality.md), pesquisa, `DESIGN.md` e orientações de arquitetura e acessibilidade.

## Licença

Distribuído sob a [Licença MIT](LICENSE).
