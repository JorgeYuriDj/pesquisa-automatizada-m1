#!/usr/bin/env python3
"""Rebuild the published texts from their sources and fatos.json, and check that they are identical.

Reconstroi os textos publicados a partir das fontes e de fatos.json e confere se sao identicos.

Every number in the paper and in the product sheet is written in the source files as a marker such as
{{corrida_s}}. This script replaces each marker with the value recorded in fatos.json and compares the
result with the published file, byte by byte.

Usage / uso (at the repository root / na raiz do repositorio):
    python3 fatos/reconstruir_textos.py
"""
import hashlib
import json
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FATOS = json.loads((RAIZ / 'fatos' / 'fatos.json').read_text(encoding='utf-8'))['fatos']
MARC = re.compile(r'\{\{([a-z0-9_]+)(\|en)?\}\}')
PARES = [
    ('artigo/en/ARTIGO-AUDITORIA-en.fonte.md', 'artigo/en/ARTIGO-AUDITORIA-en.md'),
    ('artigo/pt/ARTIGO-AUDITORIA-pt.fonte.md', 'artigo/pt/ARTIGO-AUDITORIA-pt.md'),
    ('produto/FOLHA-DE-PRODUTO.fonte.md', 'produto/FOLHA-DE-PRODUTO.md'),
]

falhas = 0
for fonte, saida in PARES:
    texto = (RAIZ / fonte).read_text(encoding='utf-8')
    gerado = MARC.sub(lambda m: FATOS[m.group(1)]['en' if m.group(2) else 'pt'], texto)
    publicado = (RAIZ / saida).read_text(encoding='utf-8')
    igual = gerado == publicado
    falhas += not igual
    print(('IDENTICAL  ' if igual else 'DIFFERENT  ') + saida + '  sha256 ' + hashlib.sha256(publicado.encode('utf-8')).hexdigest())
sys.exit(1 if falhas else 0)
