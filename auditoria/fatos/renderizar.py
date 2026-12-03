#!/usr/bin/env python3
"""Preenche o texto-fonte com os fatos e recusa numeros sem origem.

Garantias (alcance lexical; nao substitui revisao semantica):
- Antes de renderizar, reextrai os fatos das fontes para um arquivo temporario e exige igualdade
  byte a byte com fatos.json. Um fatos.json adulterado (valor ou forma escrita) e recusado.
- Cada marcador {{id}} precisa existir em fatos.json.
- Fora dos marcadores, todo algarismo e todo cardinal da lista EXTENSO (ver limites abaixo) precisam estar
  num trecho da lista fechada de permitidos.json, cada trecho com categoria e motivo.
- Grava um recibo com os sha256 do texto-fonte, de fatos.json, de permitidos.json, dos dois
  programas e da saida.

Uso (na raiz do repositorio ou em qualquer pasta):
  python3 -I docs/rascunhos/v2/fatos/renderizar.py <fonte.md> <saida.md>
"""
import hashlib, json, os, re, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..'))

def sha_arq(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

fonte_path, saida_path = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
erros = []

# 1. fatos.json precisa ser identico a uma extracao nova
fatos_path = os.path.join(AQUI, 'fatos.json')
with tempfile.TemporaryDirectory() as tmp:
    novo = os.path.join(tmp, 'fatos.json')
    r = subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'extrair_fatos.py'), novo],
                       cwd=RAIZ, capture_output=True, text=True)
    if r.returncode != 0:
        print('RECUSADO: extracao falhou\n' + r.stdout + r.stderr); sys.exit(1)
    if open(novo, 'rb').read() != open(fatos_path, 'rb').read():
        print('RECUSADO: fatos.json difere da extracao feita agora a partir das fontes'); sys.exit(1)
fatos = json.load(open(fatos_path, encoding='utf-8'))['fatos']
perm = json.load(open(os.path.join(AQUI, 'permitidos.json'), encoding='utf-8'))
permitidos = perm['permitidos']
for p in permitidos:
    if not p.get('categoria') or not p.get('motivo'):
        erros.append(f'permitido sem categoria ou motivo: {p}')

texto = open(fonte_path, encoding='utf-8').read()
MARC = re.compile(r'\{\{([a-z0-9_]+)(\|en)?\}\}')
for m in MARC.finditer(texto):
    if m.group(1) not in fatos:
        erros.append(f'marcador sem fato: {m.group(0)}')

# Cardinais por extenso: lista gerada de forma sistematica (PT e EN). Limites declarados:
# "um", "uma", "one" e "a/an" nao entram, porque sao indistinguiveis de artigos por regra lexical;
# ordinais ("primeira", "segunda") tambem nao entram. Esses casos dependem da revisao semantica.
_PT_UNI = ['dois', 'duas', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove']
_PT_DEZ = ['dez', 'onze', 'doze', 'treze', 'catorze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove']
_PT_DEZENAS = ['vinte', 'trinta', 'quarenta', 'cinquenta', 'sessenta', 'setenta', 'oitenta', 'noventa']
_PT_CENT = ['cem', 'cento', 'duzentos', 'duzentas', 'trezentos', 'trezentas', 'quatrocentos', 'quatrocentas', 'quinhentos',
            'quinhentas', 'seiscentos', 'seiscentas', 'setecentos', 'setecentas', 'oitocentos', 'oitocentas', 'novecentos', 'novecentas']
_PT_GRAND = ['mil', 'milhão', 'milhões', 'bilhão', 'bilhões', 'trilhão', 'trilhões', 'dezena', 'dezenas', 'centena', 'centenas',
             'milhar', 'milhares', 'dúzia', 'dúzias', 'metade', 'dobro', 'triplo', 'quádruplo', 'par de']
_EN = ['two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
       'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy',
       'eighty', 'ninety', 'hundred', 'hundreds', 'thousand', 'thousands', 'million', 'millions', 'billion', 'billions',
       'dozen', 'dozens', 'half', 'twice', 'double', 'triple', 'couple of', 'pair of']
EXTENSO = _PT_UNI + _PT_DEZ + _PT_DEZENAS + _PT_CENT + _PT_GRAND + _EN
RX_EXT = re.compile(r'(?<![\wÀ-ÿ])(' + '|'.join(EXTENSO) + r')(?![\wÀ-ÿ])', re.I)

sem_marc = MARC.sub(' ', texto)
em_ref = False
for n, linha in enumerate(sem_marc.splitlines(), 1):
    if linha.strip() in ('## Referências', '## References'):
        em_ref = True
    if em_ref and hashlib.sha256(texto.splitlines()[n - 1].encode()).hexdigest() in perm.get('referencias_sha256', {}):
        continue                     # so entradas bibliograficas fixadas por hash ficam isentas
    resto = linha
    for p in sorted(permitidos, key=lambda p: len(p['trecho']), reverse=True):
        resto = resto.replace(p['trecho'], ' ')
    for pad in perm.get('padroes', []):
        resto = re.sub(pad['regex'], ' ', resto)
    m = re.search(r'\d', resto)
    if m:
        erros.append(f'linha {n}: algarismo sem fato: ...{resto[max(0, m.start() - 30):m.start() + 30]}...')
    m = RX_EXT.search(resto)
    if m:
        erros.append(f'linha {n}: numero por extenso sem fato: "{m.group(0)}" em ...{resto[max(0, m.start() - 40):m.end() + 30]}...')

if erros:
    print('RECUSADO:\n' + '\n'.join(erros)); sys.exit(1)

usados = set()
def troca(m):
    usados.add(m.group(1))
    return fatos[m.group(1)]['en' if m.group(2) else 'pt']
open(saida_path, 'w', encoding='utf-8').write(MARC.sub(troca, texto))
rec = {'fonte': os.path.relpath(fonte_path, RAIZ), 'saida': os.path.relpath(saida_path, RAIZ),
       'sha256': {'fonte': sha_arq(fonte_path), 'fatos': sha_arq(fatos_path),
                  'permitidos': sha_arq(os.path.join(AQUI, 'permitidos.json')),
                  'extrair_fatos.py': sha_arq(os.path.join(AQUI, 'extrair_fatos.py')),
                  'renderizar.py': sha_arq(os.path.abspath(__file__)), 'saida': sha_arq(saida_path)},
       'fatos_usados': sorted(usados)}
open(saida_path + '.recibo.json', 'w', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False, indent=1) + '\n')
print(f'OK: {len(usados)} fatos aplicados; fatos reextraidos e identicos; nenhum algarismo nem cardinal da lista EXTENSO sem origem (um/uma, artigos e ordinais ficam para a revisao semantica).')
