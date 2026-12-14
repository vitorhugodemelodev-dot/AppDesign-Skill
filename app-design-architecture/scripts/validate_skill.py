#!/usr/bin/env python3
"""Validação estrutural simples, sem dependências; não substitui testes do agente."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []
main = root / 'SKILL.md'
if not main.is_file():
    print('ERRO: SKILL.md ausente')
    sys.exit(1)
text = main.read_text(encoding='utf-8')
match = re.match(r'\A---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)
if not match:
    errors.append('Frontmatter YAML delimitado por --- ausente')
else:
    front = match.group(1)
    name_match = re.search(r'^name:\s*(.+?)\s*$', front, re.MULTILINE)
    desc_match = re.search(r'^description:\s*(.+?)\s*$', front, re.MULTILINE)
    name = name_match.group(1).strip('"\'') if name_match else ''
    desc = desc_match.group(1).strip('"\'') if desc_match else ''
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
        errors.append('name inválido')
    if name != root.name:
        errors.append('name deve ser igual ao nome do diretório')
    if not (1 <= len(desc) <= 1024):
        errors.append('description deve ter entre 1 e 1024 caracteres')

required = [
    'references/pesquisa-e-generos.md', 'references/ux-e-acessibilidade.md',
    'references/arquitetura.md', 'references/validacao.md', 'references/fontes.md',
    'references/superficies-e-notificacoes.md', 'references/qualidade-percebida.md',
    'references/prototipos-mobile-e-avaliacao.md',
    'assets/design-template.md', 'assets/architecture-template.md',
    'examples/exemplo-app-habitos.md', 'evaluations/cenarios.md',
]
for relative in required:
    if not (root / relative).is_file():
        errors.append(f'Arquivo ausente: {relative}')
for reference in re.findall(r'`((?:references|assets|examples|evaluations)/[^`]+\.md)`', text):
    if not (root / reference).is_file():
        errors.append(f'Referência quebrada em SKILL.md: {reference}')
if errors:
    for error in errors:
        print(f'ERRO: {error}')
    sys.exit(1)
print(f'OK: {root.name}; frontmatter básico e {len(required)} arquivos verificados.')
print('Observação: verificação estrutural, não é parser YAML nem auditoria de conteúdo.')
