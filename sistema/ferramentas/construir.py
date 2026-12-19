"""Junta a parte comum (faixa, aviso, selo, marca de água, script do formulário) a cada prévia v2.
Uso (na raiz do repo): python3 sistema/ferramentas/construir.py <corpo.html> <slug> "<Nome curto>" "<cor escura>" "<cor destaque>"
Escreve <slug>/template.html. Depois: montar.py <slug>/template.html <slug>/index.html"""
import sys
corpo, slug, nome, escura, destaque = sys.argv[1:6]

TOPO = f"""<style>
.demo{{background:{escura};color:rgba(255,255,255,.78);font-size:13px;line-height:1.45;padding:8px 20px;text-align:center;font-family:system-ui,-apple-system,"Segoe UI",Arial,sans-serif}}
.demo strong{{color:#fff;font-weight:600}}
.marca-agua{{position:fixed;inset:0;z-index:40;pointer-events:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='340' height='220'%3E%3Ctext x='20' y='140' transform='rotate(-24 170 110)' font-family='Arial,sans-serif' font-size='22' font-weight='700' fill='%2316212A' fill-opacity='0.05'%3EPR%C3%89VIA GRATUITA%3C/text%3E%3C/svg%3E")}}
.selo{{position:fixed;left:12px;bottom:84px;z-index:45;display:flex;align-items:center;gap:8px;background:#16212A;color:#fff;font:600 14px/1.2 system-ui,-apple-system,"Segoe UI",Arial,sans-serif;padding:9px 14px;border-radius:999px;border:0;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.18)}}
.selo .ponto{{width:8px;height:8px;border-radius:50%;background:{destaque}}}
@media(min-width:900px){{.selo{{bottom:20px;left:20px}}}}
dialog.aviso{{margin:auto;max-height:calc(100% - 32px);overflow:auto;border:0;border-radius:12px;padding:0;max-width:520px;width:calc(100% - 32px);color:#1C2226;box-shadow:0 20px 60px rgba(0,0,0,.3);font:16px/1.55 system-ui,-apple-system,"Segoe UI",Arial,sans-serif}}
dialog.aviso::backdrop{{background:rgba(10,20,28,.62)}}
.aviso .topo{{background:{escura};color:#fff;padding:22px 26px}}
.aviso .topo p{{font-size:14px;color:{destaque};font-weight:700;margin:0 0 4px}}
.aviso h2{{font-size:28px;line-height:1.1;color:#fff;margin:0}}
.aviso .corpo{{padding:22px 26px 26px;display:grid;gap:12px}}
.aviso .corpo p{{margin:0}}
.aviso ul{{padding-left:20px;display:grid;gap:6px;color:#34414B;margin:0}}
.aviso button{{margin-top:8px;width:100%;min-height:50px;border:0;border-radius:8px;background:{escura};color:#fff;font:700 16px system-ui,-apple-system,"Segoe UI",Arial,sans-serif;cursor:pointer}}
</style>
<p class="demo"><strong>Prévia gratuita</strong> preparada pela Buscaon para mostrar como o site da {nome} pode ficar. Não é o site oficial.</p>
<div class="marca-agua" aria-hidden="true"></div>
<button class="selo" type="button" id="abrir-aviso"><span class="ponto" aria-hidden="true"></span>Prévia gratuita, não é o site oficial</button>
<dialog class="aviso" id="aviso" aria-labelledby="aviso-t">
  <div class="topo"><p>Buscaon</p><h2 id="aviso-t">Isto é uma prévia gratuita</h2></div>
  <div class="corpo">
    <p>Preparámos esta demonstração para mostrar como o site da <b>{nome}</b> poderia ficar.</p>
    <ul>
      <li>Não é o site oficial da {nome} e não foi feito em nome dela.</li>
      <li>Usámos só informação que a {nome} já publica (contactos, serviços e fotografias públicas), para a prévia ser realista.</li>
      <li>O formulário não envia nem guarda nenhum dado.</li>
      <li>Se a {nome} não quiser esta prévia online, basta responder ao nosso e-mail e retiramo-la.</li>
    </ul>
    <button type="button" id="fechar-aviso">Ver a prévia</button>
  </div>
</dialog>
"""

JS = f"""<script>
{{
  const d=document.getElementById('aviso');
  const abrir=()=>{{try{{d.showModal()}}catch(e){{d.setAttribute('open','')}}}};
  document.getElementById('fechar-aviso').addEventListener('click',()=>{{d.close();try{{sessionStorage.setItem('aviso-visto','1')}}catch(e){{}}}});
  document.getElementById('abrir-aviso').addEventListener('click',abrir);
  let visto=false;try{{visto=sessionStorage.getItem('aviso-visto')==='1'}}catch(e){{}}
  if(!visto&&!location.search.includes('captura'))abrir();
}}
{{
  const f=document.getElementById('orcamento-form');
  if(f){{
    const regras=[['nome','Escreva o seu nome.',v=>v.trim().length>1],['tel','Escreva um telefone com 9 dígitos.',v=>/^\\s*(\\+?351)?\\s*[29]\\d{{2}}\\s?\\d{{3}}\\s?\\d{{3}}\\s*$/.test(v)]];
    const marcar=(id,msg)=>{{const i=document.getElementById(id);i.setAttribute('aria-invalid',msg?'true':'false');i.setAttribute('aria-describedby',id+'-e');document.getElementById(id+'-e').textContent=msg||''}};
    regras.forEach(([id])=>document.getElementById(id).addEventListener('input',()=>marcar(id,'')));
    f.addEventListener('submit',e=>{{
      e.preventDefault();let primeiro=null;
      regras.forEach(([id,msg,ok])=>{{if(ok(document.getElementById(id).value)){{marcar(id,'')}}else{{marcar(id,msg);primeiro=primeiro||id}}}});
      if(primeiro){{document.getElementById(primeiro).focus();return}}
      const est=document.getElementById('estado');est.classList.add('ok');
      est.textContent='Isto é uma demonstração: num site real, este pedido chegava agora ao e-mail da {nome}.';
    }});
  }}
}}
</script>"""

t = open(corpo, encoding="utf-8").read()
assert "{{TOPO}}" in t and "{{JS}}" in t and 'name="robots" content="noindex' in t and 'id="orcamento-form"' in t and 'id="estado"' in t
t = t.replace("{{TOPO}}", TOPO).replace("{{JS}}", JS)
open(f"{slug}/template.html", "w", encoding="utf-8").write(t)
print("ok", slug)
