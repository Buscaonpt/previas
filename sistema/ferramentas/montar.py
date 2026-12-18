"""Junta num so ficheiro HTML as letras e imagens marcadas com {{B64:caminho}}.
Uso: python3 sistema/ferramentas/montar.py <modelo.html> <saida.html>
Os caminhos sao relativos a raiz do repositorio (corra a partir da raiz)."""
import base64, re, sys
tpl, out = sys.argv[1:3]
h = open(tpl, encoding='utf-8').read()
h = re.sub(r'\{\{B64:([^}]+)\}\}', lambda m: base64.b64encode(open(m.group(1), 'rb').read()).decode(), h)
open(out, 'w', encoding='utf-8').write(h)
print(out, len(h))
