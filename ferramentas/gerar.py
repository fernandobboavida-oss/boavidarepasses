#!/usr/bin/env python3
"""Gera as páginas dos carros do Boa Vida Repasses e a lista do estoque na página inicial.

Uso: python3 ferramentas/gerar.py
Lê ferramentas/carros.json. Cada carro precisa da pasta estoque/<slug>/ com site1.jpg..siteN.jpg,
laudo-cautelar.pdf (com placa, chassi, motor e o nome do solicitante borrados) e laudo-capa.jpg.
status: "disponivel" (aparece no estoque) ou "vendido" (some do estoque; a página avisa que foi vendido).
"""
import hashlib, html, json, os, re, urllib.parse

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONE = "5521981360164"
E = html.escape


ARQS = r"site\d+\.jpg|externo-capa\.jpg|interno-capa\.jpg|laudo-capa\.jpg|externo\.mp4|interno\.mp4|laudo-cautelar\.pdf"


def ver(pasta, nome):
    """nome?v=<hash do arquivo>: quando o arquivo muda, o navegador baixa de novo."""
    fp = os.path.join(pasta, nome)
    if not os.path.exists(fp):
        return nome
    return nome + "?v=" + hashlib.md5(open(fp, "rb").read()).hexdigest()[:8]


def versionar(pasta, doc):
    return re.sub(r'(["\'])(' + ARQS + r')(["\'])', lambda m: m.group(1) + ver(pasta, m.group(2)) + m.group(3), doc)


def km(n):
    return f"{n:,}".replace(",", ".")


WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'


def pagina(slug, c):
    nome, ver = c["nome"], c["versao"]
    vendido = c.get("status") == "vendido"
    msg = (f"Olá, Fernando! Vim pelo site da Boa Vida Repasses. Vi que o {nome} já foi repassado e quero saber dos próximos carros."
           if c.get("status") == "vendido" else
           f"Olá, Fernando! Vim pelo site da Boa Vida Repasses e quero negociar o {nome} {ver} ({km(c['km'])} km).")
    wa = f"https://wa.me/{FONE}?text=" + urllib.parse.quote(msg)
    fotos = "".join(f'<img src="site{i}.jpg" alt="{E(nome)}, foto {i}" loading="{"eager" if i == 1 else "lazy"}">' for i in range(1, c["fotos"] + 1))
    minis = "".join(f'<button type="button" data-i="{i-1}" aria-label="Foto {i}"><img src="site{i}.jpg" alt="" loading="lazy"></button>' for i in range(1, c["fotos"] + 1))
    lau = c["laudo"]
    consulta = lau.get("tipo") == "consulta"   # sem cautelar ainda: mostra a consulta de leilão/histórico
    selo_laudo = "" if vendido else ("Laudo cautelar em breve" if consulta else f'Laudo cautelar: {lau["resultado"].lower()}')
    selos = ("" if vendido else f'<span class="selo ok">{E(selo_laudo)}</span>') + "".join(f'<span class="selo">{E(s)}</span>' for s in c.get("selos", []))
    if not vendido and c.get("abaixo_fipe"):
        selos = f'<span class="selo fipe">{int(c["abaixo_fipe"])}% abaixo da FIPE</span>' + selos
    if not vendido and c.get("negociacao"):
        selos = '<span class="selo neg">Em negociação</span>' + selos
    dados = [("Ano", c["ano"])] + ([] if vendido else [("Km", km(c["km"]))]) + [("Câmbio", c["cambio"]), ("Combustível", c["combustivel"])]
    dados_html = "".join(f"<li><small>{E(a)}</small><b>{E(b)}</b></li>" for a, b in dados)
    aviso = '<div class="vendido-aviso">Este carro já foi vendido. Veja os outros carros disponíveis.</div>' if vendido else ""
    botao = (f'<a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{WA_SVG}Negociar no WhatsApp</a>'
             if not vendido else '<a class="btn btn-wa" href="../../#estoque">Ver carros disponíveis</a>')
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<title>{E(nome)} {E(ver)} · Boa Vida Repasses</title>
<meta name="description" content="{E(nome)} {E(ver)}, {"" if vendido else km(c['km']) + " km, "}{E(c['cambio'].lower())}. {"Já repassado." if vendido else "Fotos e laudo cautelar."} Venda para revendedores.">
<meta property="og:title" content="{E(nome)} {E(ver)} · Boa Vida Repasses">
<meta property="og:description" content="{"" if vendido else km(c['km']) + " km · "}{E(c['cambio'])} · {"já repassado" if vendido else "laudo cautelar"}. Venda para lojistas e revendedores.">
<meta property="og:image" content="https://boavidarepasses.com.br/estoque/{slug}/site1.jpg">
<link rel="icon" href="../../img/icone.png">
<meta name="theme-color" content="#112345">
<link rel="stylesheet" href="../../css/site.css?v=22">
</head>
<body data-pagina="carro" data-carro="{html.escape(c['nome'])}">
<header class="topo">
  <div class="wrap">
    <a class="marca" href="../../"><img src="../../img/icone.png" alt=""><span>BOA VIDA <b>REPASSES</b></span></a>
    <nav class="menu" aria-label="Seções"><a href="../../#estoque">Carros disponíveis</a><a href="../../#como-funciona">Como funciona</a><a href="../../#quem-sou">Quem sou</a></nav>
    <a class="btn btn-wa btn-pq" href="{wa}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a>
  </div>
</header>
<main class="wrap">
  <a class="voltar" href="../../#estoque">← Todos os carros</a>
  <section class="carro-topo">
    <div class="galeria">
      <div class="foto-wrap">
        <div class="trilho" id="trilho">{fotos}</div>
        <button class="gal-btn ant" type="button" aria-label="Foto anterior">‹</button>
        <button class="gal-btn prox" type="button" aria-label="Próxima foto">›</button>
        <span class="contador" id="contador">1/{c["fotos"]}</span>
      </div>
      <div class="miniaturas" id="minis">{minis}</div>
    </div>
    <div class="ficha">
      {aviso}
      <h1>{E(nome)}</h1>
      <p class="versao">{E(ver)}</p>
      <ul class="dados">{dados_html}</ul>
      <div class="selos">{selos}</div>
      {"" if vendido else '<p class="valor-linha">Valor passado no grupo e no WhatsApp.</p>'}
      <div class="acoes">{botao if vendido else f'<a class="btn btn-wa so-pc" href="{wa}" target="_blank" rel="noopener">{WA_SVG}Consultar valor no WhatsApp</a>'}<a class="btn btn-grupo" href="https://chat.whatsapp.com/CIY8oOXOER24iEDY2fz8aT" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm-8 0a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm0 2c-2.7 0-8 1.3-8 4v3h16v-3c0-2.7-5.3-4-8-4zm8 0c-.3 0-.7 0-1.1.1 1.3.9 2.1 2.2 2.1 3.9v3h7v-3c0-2.7-5.3-4-8-4z"/></svg>Entrar no grupo de repasse</a></div>
    </div>
  </section>

  {"" if (vendido or not c.get("videos")) else f'''<section class="band videos-carro" style="padding-top:0">
    <h2>Vídeos do carro</h2>
    <p class="sub">Eu mostrando o carro por fora e por dentro, com os detalhes. Os vídeos têm legenda.</p>
    <div class="videos-grade">
      <figure><video controls playsinline preload="none" poster="externo-capa.jpg" data-video="externo"><source src="externo.mp4" type="video/mp4"></video><figcaption>Por fora</figcaption></figure>
      <figure><video controls playsinline preload="none" poster="interno-capa.jpg" data-video="interno"><source src="interno.mp4" type="video/mp4"></video><figcaption>Por dentro</figcaption></figure>
    </div>
  </section>'''}
  {"" if (vendido or not c.get("observacoes")) else f'''<section class="band" style="padding-top:0">
    <h2>Observações</h2>
    <ul class="obs-lista">{"".join(f"<li>{E(x)}</li>" for x in c["observacoes"])}</ul>
  </section>'''}
  {"" if vendido else f'''  <section class="band" style="padding-top:0">
    <h2>{"Consulta de leilão e histórico" if consulta else "Laudo cautelar"}</h2>
    <div class="laudo-box">
      <a href="laudo-cautelar.pdf" target="_blank" rel="noopener"><img src="laudo-capa.jpg" alt="Primeira página do {"documento" if consulta else "laudo cautelar"}" loading="lazy"></a>
      <div>
        <h3>{E(lau["resultado"])}</h3>
        <p>{(f'Consulta {E(lau["empresa"])} feita em {E(lau["data"])}.' if consulta else f'Vistoria cautelar feita pela {E(lau["empresa"])} em {E(lau["data"])}.')}{(" " + E(lau["obs"])) if lau.get("obs") else ""} {"O laudo cautelar sai em breve e entra aqui. Placa, chassi e dados do proprietário aparecem borrados." if consulta else "Todos os itens analisados, com fotos, estão no laudo. Placa, chassi e dados de identificação aparecem borrados."}</p>
        <a class="btn btn-laudo" href="laudo-cautelar.pdf" target="_blank" rel="noopener">{"Abrir a consulta completa" if consulta else "Abrir o laudo completo"}</a>
      </div>
    </div>
  </section>'''}


  <section class="band" style="padding-top:0">
    <h2>Condições do repasse</h2>
    <div class="cond">
      <div><b>Pagamento</b><span>À vista, por PIX ou TED.</span></div>
      <div><b>Documento</b><span>Sem pendência e liberação do ATPV-e rápida.</span></div>
      <div><b>Troca</b><span>Não aceito troca.</span></div>
      <div><b>Retirada</b><span>Nova Iguaçu/RJ.</span></div>
    </div>
  </section>

  {"" if not vendido else f'''  <section class="band final">
    <h2>{"Esse já foi repassado" if vendido else "Interessou?"}</h2>
    <p class="sub">{"Os próximos carros e os valores saem primeiro no grupo de repasse." if vendido else "Me chama no WhatsApp com o nome do carro. A negociação é direta comigo."}</p>
    <div class="acoes">{botao}<a class="btn btn-grupo" href="https://chat.whatsapp.com/CIY8oOXOER24iEDY2fz8aT" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm-8 0a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm0 2c-2.7 0-8 1.3-8 4v3h16v-3c0-2.7-5.3-4-8-4zm8 0c-.3 0-.7 0-1.1.1 1.3.9 2.1 2.2 2.1 3.9v3h7v-3c0-2.7-5.3-4-8-4z"/></svg>Entrar no grupo de repasse</a></div>
  </section>'''}
</main>
<footer>
  <div class="wrap">
    <span><b style="color:#fff">Boa Vida Repasses</b> · venda de veículos para revendedores · Nova Iguaçu/RJ</span>
    <span><a href="https://www.instagram.com/boavidarepasses/" target="_blank" rel="noopener">@boavidarepasses</a> · <a href="{wa}" target="_blank" rel="noopener">(21) 98136-0164</a></span>
  </div>
</footer>
<a class="flutuante so-pc-flut" href="{wa}" target="_blank" rel="noopener" aria-label="Chamar no WhatsApp">{WA_SVG}</a>
{"" if vendido else f'<div class="barra-carro"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{WA_SVG}Consultar valor no WhatsApp</a></div>'}
<script>
{{
  const t = document.getElementById("trilho"), n = t.children.length, cont = document.getElementById("contador");
  const minis = [...document.querySelectorAll("#minis button")];
  const atual = () => Math.round(t.scrollLeft / t.clientWidth);
  const ir = (i) => t.scrollTo({{left: ((i + n) % n) * t.clientWidth, behavior: "smooth"}});
  document.querySelector(".gal-btn.ant").onclick = () => ir(atual() - 1);
  document.querySelector(".gal-btn.prox").onclick = () => ir(atual() + 1);
  minis.forEach((b) => b.onclick = () => ir(+b.dataset.i));
  const marca = () => {{ const i = atual(); cont.textContent = (i + 1) + "/" + n; minis.forEach((b, k) => b.setAttribute("aria-current", k === i)); }};
  t.addEventListener("scroll", () => requestAnimationFrame(marca)); marca();
  document.addEventListener("keydown", (e) => {{ if (e.key === "ArrowLeft") ir(atual() - 1); if (e.key === "ArrowRight") ir(atual() + 1); }});
}}
</script>
<script src="../../js/rastreio.js?v=6" defer></script>
</body>
</html>
'''


def main():
    dados = json.load(open(os.path.join(RAIZ, "ferramentas", "carros.json"), encoding="utf-8"))
    lista = []
    vendidos = []
    mudou_json = False
    for slug, c in dados.items():
        pasta = os.path.join(RAIZ, "estoque", slug)
        if c.get("manual"):
            # página feita à mão (ex.: cota de lancha): não é gerada aqui, só entra na lista da página inicial
            if c.get("status", "disponivel") == "disponivel":
                lista.append({"pasta": f"estoque/{slug}", "nome": c["nome"], "versao": c["versao"], "foto": ver(pasta, c.get("foto", "site1.jpg")),
                              "linha": c["linha"], "mini": c.get("mini", ""), "btn": c.get("btn", ""), "wabtn": c.get("wabtn", ""), "chips": c.get("selos", []),
                              "neg": bool(c.get("negociacao")), "entrada": c.get("entrada"), "fipe_pct": c.get("abaixo_fipe")})
            print("ok (manual)", slug)
            continue
        if c.get("status") == "vendido":
            # carro repassado não mostra as fotos com o km (foto_km: número ou lista): sai do site e as fotos seguintes sobem uma posição
            ns = c.pop("foto_km", None)
            ns = [ns] if isinstance(ns, int) else (ns or [])
            for n in sorted(ns, reverse=True):
                if os.path.exists(os.path.join(pasta, f"site{n}.jpg")):
                    os.remove(os.path.join(pasta, f"site{n}.jpg"))
                    for i in range(n + 1, c["fotos"] + 1):
                        os.rename(os.path.join(pasta, f"site{i}.jpg"), os.path.join(pasta, f"site{i-1}.jpg"))
                    c["fotos"] -= 1
                    mudou_json = True
        doc = versionar(pasta, pagina(slug, c))
        if c.get("status") == "vendido":
            # regra do Fernando: carro repassado nunca mostra km nem cautelar
            texto = re.sub(r"<[^>]+>", " ", doc).lower()
            proibido = [p for p in ("cautelar", "laudo", " km") + ((km(c["km"]),) if c.get("km") else ()) if p in texto or p in doc.lower()]
            if proibido:
                raise SystemExit(f"ERRO: {slug} está repassado e a página ainda mostra {proibido}")
        open(os.path.join(pasta, "index.html"), "w", encoding="utf-8").write(doc)
        if c.get("status") == "vendido":
            # carro repassado não mostra laudo nem vídeos: os arquivos saem do site
            for f in ("laudo-cautelar.pdf", "laudo-capa.jpg", "externo.mp4", "interno.mp4", "externo-capa.jpg", "interno-capa.jpg"):
                fp = os.path.join(pasta, f)
                if os.path.exists(fp):
                    os.remove(fp)
                    print("  apagado (vendido):", slug, f)
        if c.get("status", "disponivel") == "disponivel":
            lista.append({"pasta": f"estoque/{slug}", "nome": c["nome"], "versao": c["versao"], "ano": c["ano"],
                          "km": km(c["km"]), "cambio": c["cambio"], "foto": ver(pasta, "site1.jpg"),
                          "chips": c.get("selos", []),
                          # status (Disponível / Em negociação), "Chegou hoje" e % abaixo da FIPE; o preço nunca vai para o site
                          "neg": bool(c.get("negociacao")), "entrada": c.get("entrada"), "fipe_pct": c.get("abaixo_fipe"),
                          "mini": "Laudo cautelar em breve · Nova Iguaçu/RJ" if (c.get("laudo") or {}).get("tipo") == "consulta" else ""})
        elif c.get("status") == "vendido":
            vendidos.append({"pasta": f"estoque/{slug}", "nome": c["nome"], "versao": c["versao"], "ano": c["ano"],
                             "foto": ver(pasta, "site1.jpg"), "quando": c.get("vendido_em", "")})
        print("ok", slug)
    if mudou_json:
        cj = os.path.join(RAIZ, "ferramentas", "carros.json")
        open(cj, "w", encoding="utf-8").write(json.dumps(dados, ensure_ascii=False, indent=1) + "\n")
    p = os.path.join(RAIZ, "index.html")
    s = open(p, encoding="utf-8").read()
    s, k = re.subn(r"const CARROS = \[.*?\];", "const CARROS = " + json.dumps(lista, ensure_ascii=False) + ";", s, flags=re.S)
    assert k == 1
    # a data da venda só ordena a lista; nunca vai para o site (regra do Fernando)
    vendidos.sort(key=lambda v: "-".join(reversed(v["quando"].split("/"))) if v["quando"] else "9999", reverse=True)
    s, k = re.subn(r"const VENDIDOS = \[.*?\];", "const VENDIDOS = " + json.dumps([{k: x for k, x in v.items() if k != "quando"} for v in vendidos[:6]], ensure_ascii=False) + ";", s, flags=re.S)
    assert k == 1
    open(p, "w", encoding="utf-8").write(s)
    print("estoque:", len(lista), "carro(s) · vendidos:", len(vendidos))


if __name__ == "__main__":
    main()
