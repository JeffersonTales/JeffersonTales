"""Gera as imagens do README em assets/: banner, terminal, pilares e trajetória.

Tudo é SVG feito à mão (sem serviço de terceiros), com animações em CSS que o GitHub mantém nas imagens.
Rodar depois de mudar algum texto: python scripts/gerar_arte.py
"""
from pathlib import Path
from xml.sax.saxutils import escape as e

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONTE = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"
MONO = "'Cascadia Code', 'JetBrains Mono', Consolas, 'Courier New', monospace"

FUNDO = """<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1220"/><stop offset="1" stop-color="#111a2e"/></linearGradient>
    <pattern id="grade" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M28 0H0V28" fill="none" stroke="#1d2a44" stroke-width="1"/></pattern>"""

PILARES = [
    ("Desenvolvimento", "#58a6ff", "</>", ["C# · .NET · Blazor", "Web, desktop e mobile", "APIs, integrações, ERP"]),
    ("Engenharia de Software", "#3fb950", "{ }", ["Clean Architecture · DDD", "SOLID e padrões de projeto", "Spec-Driven Development"]),
    ("Governança de TI", "#d29922", "[✓]", ["COBIT 2019 · ITIL 4", "Governança de IA agêntica", "Gestão de configuração"]),
    ("Cibersegurança Ofensiva", "#f85149", "⚔", ["Pós em andamento (2026–27)", "Labs em VMs: Kali, AD, Burp", "Network Defense Essentials"]),
]

TRAJETORIA = [
    ("2011", "Técnico em", "Informática"),
    ("2014", "Iniciação Científica", "CNPq · UCS"),
    ("2015", "Exército Brasileiro", "Aspirante a oficial"),
    ("2018", "Dev ERP e PDV", "desktop e mobile"),
    ("2019", "Análise e Desenv.", "de Sistemas · Unisinos"),
    ("2023", "Dev backend", "sistemas industriais"),
    ("2023–24", "Pós Engenharia", "de Software · Unisinos"),
    ("2024–25", "Pós Governança", "de TI · Unisinos"),
    ("2026", "Software", "sob medida"),
    ("2026–27", "Pós Cibersegurança", "Ofensiva"),
]


def banner():
    cores = "".join(
        f'<circle cx="{x}" cy="176" r="5" fill="{c}"/><text x="{x + 12}" y="181" class="pilar">{e(n)}</text>'
        for (n, c, _, _), x in zip(PILARES, (60, 255, 520, 720)))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="230" viewBox="0 0 1000 230" role="img"
     aria-label="Jéfferson Tales Canalli: Desenvolvimento, Engenharia de Software, Governança de TI e Cibersegurança Ofensiva">
  <defs>{FUNDO}
    <linearGradient id="nome" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e6edf3"/><stop offset="1" stop-color="#79c0ff"/></linearGradient>
    <clipPath id="r"><rect width="1000" height="230" rx="16"/></clipPath>
  </defs>
  <style>
    text {{ font-family: {FONTE}; }}
    .nome {{ font-size: 46px; font-weight: 800; fill: url(#nome); }}
    .cmd {{ font-family: {MONO}; font-size: 16px; fill: #7ee787; }}
    .pilar {{ font-size: 15px; fill: #c9d1d9; font-weight: 600; }}
    .loc {{ font-size: 14px; fill: #8b949e; }}
    .cursor {{ animation: pisca 1s steps(1) infinite; }}
    @keyframes pisca {{ 50% {{ opacity: 0 }} }}
    .scan {{ animation: scan 7s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateY(-40px) }} to {{ transform: translateY(260px) }} }}
    .surge {{ animation: surge 1.2s ease-out both; }}
    @keyframes surge {{ from {{ opacity: 0; transform: translateX(-12px) }} to {{ opacity: 1; transform: none }} }}
  </style>
  <g clip-path="url(#r)">
    <rect width="1000" height="230" fill="url(#bg)"/>
    <rect width="1000" height="230" fill="url(#grade)" opacity=".8"/>
    <rect class="scan" x="0" y="0" width="1000" height="36" fill="#58a6ff" opacity=".06"/>
    <circle cx="905" cy="40" r="110" fill="#58a6ff" opacity=".07"/>
    <circle cx="960" cy="200" r="70" fill="#f85149" opacity=".07"/>
    <text x="60" y="52" class="cmd surge">$ whoami<tspan class="cursor">▌</tspan></text>
    <text x="60" y="112" class="nome">Jéfferson Tales Canalli</text>
    <text x="62" y="140" class="loc">Caxias do Sul · RS · Brasil</text>
    {cores}
    <rect x="0" y="226" width="1000" height="4" fill="#58a6ff"/>
    <rect x="250" y="226" width="250" height="4" fill="#3fb950"/>
    <rect x="500" y="226" width="250" height="4" fill="#d29922"/>
    <rect x="750" y="226" width="250" height="4" fill="#f85149"/>
  </g>
</svg>
"""


def terminal():
    linhas = [
        ("cmd", '$ git log --author="Jéfferson" --visibility=public'),
        ("out", "  Quase nada por aqui... os repositórios públicos são estudos antigos."),
        ("vazio", ""),
        ("cmd", '$ git log --author="Jéfferson" --visibility=private'),
        ("err", "  fatal: permission denied (e é de propósito)"),
        ("vazio", ""),
        ("cmd", "$ git shortlog --summary --all-time"),
        ("ok", "  ▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▱  quase tudo acontece em repositórios privados"),
        ("out", "  → o gráfico de contribuições lá embaixo mostra o ritmo real"),
    ]
    n = len(linhas)
    corpo = []
    for i, (tipo, texto) in enumerate(linhas):
        ini = 4 + i * 8  # % do ciclo em que a linha aparece
        corpo.append(f'<text x="28" y="{78 + i * 22}" class="{tipo} l{i}">{e(texto)}</text>')
        corpo.append(f".l{i} {{ animation: l{i} 14s infinite; }} "
                     f"@keyframes l{i} {{ 0%,{ini}% {{ opacity: 0 }} {ini + 2}%,94% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}")
    textos = "\n    ".join(c for c in corpo if c.startswith("<text"))
    estilos = "\n    ".join(c for c in corpo if not c.startswith("<text"))
    altura = 78 + n * 22 + 8
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{altura}" viewBox="0 0 1000 {altura}" role="img"
     aria-label="Terminal: quase todo o meu código está em repositórios privados">
  <style>
    text {{ font-family: {MONO}; font-size: 15px; white-space: pre; }}
    .cmd {{ fill: #e6edf3; }} .out {{ fill: #8b949e; }} .err {{ fill: #ff7b72; }} .ok {{ fill: #7ee787; }}
    .tit {{ font-family: {FONTE}; font-size: 13px; fill: #8b949e; }}
    {estilos}
  </style>
  <rect width="1000" height="{altura}" rx="12" fill="#0d1117" stroke="#30363d"/>
  <rect width="1000" height="38" rx="12" fill="#161b22"/><rect y="26" width="1000" height="12" fill="#161b22"/>
  <circle cx="24" cy="19" r="6" fill="#ff5f56"/><circle cx="44" cy="19" r="6" fill="#ffbd2e"/><circle cx="64" cy="19" r="6" fill="#27c93f"/>
  <text x="500" y="24" class="tit" text-anchor="middle">jefferson@github: ~/repositorios</text>
    {textos}
</svg>
"""


def pilares():
    cards = []
    for i, (nome, cor, icone, itens) in enumerate(PILARES):
        x = 8 + i * 248
        lis = "".join(f'<text x="{x + 20}" y="{128 + j * 24}" class="it">› {e(t)}</text>' for j, t in enumerate(itens))
        cards.append(f"""<g class="card c{i}">
    <rect x="{x}" y="8" width="232" height="208" rx="12" fill="#0d1117" stroke="#30363d"/>
    <rect x="{x}" y="8" width="232" height="5" rx="2" fill="{cor}"/>
    <text x="{x + 20}" y="62" class="ic" fill="{cor}">{e(icone)}</text>
    <text x="{x + 20}" y="96" class="nm">{e(nome)}</text>
    {lis}
  </g>""")
    anim = " ".join(f".c{i} {{ animation: sobe 0.7s ease-out {0.15 * i:.2f}s both; }}" for i in range(4))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="224" viewBox="0 0 1000 224" role="img"
     aria-label="Quatro pilares: Desenvolvimento, Engenharia de Software, Governança de TI e Cibersegurança Ofensiva">
  <style>
    text {{ font-family: {FONTE}; }}
    .ic {{ font-family: {MONO}; font-size: 30px; font-weight: 700; }}
    .nm {{ font-size: 16.5px; font-weight: 700; fill: #e6edf3; }}
    .it {{ font-size: 13.5px; fill: #8b949e; }}
    @keyframes sobe {{ from {{ opacity: 0; transform: translateY(14px) }} to {{ opacity: 1; transform: none }} }}
    {anim}
  </style>
  {"".join(cards)}
</svg>
"""


def trajetoria():
    n = len(TRAJETORIA)
    x0, x1 = 75, 915
    passo = (x1 - x0) / (n - 1)
    nos = []
    for i, (ano, a, b) in enumerate(TRAJETORIA):
        x = x0 + i * passo
        cima = i % 2 == 0
        ya = 70 if cima else 196
        atual = i == n - 1
        cor = "#79c0ff" if atual else "#58a6ff"
        nos.append(f"""<g class="n n{i}">
    <line x1="{x:.0f}" y1="{118 if cima else 142}" x2="{x:.0f}" y2="{ya + (12 if cima else -30)}" stroke="#30363d"/>
    <circle cx="{x:.0f}" cy="130" r="{9 if atual else 7}" fill="#0d1117" stroke="{cor}" stroke-width="3"/>
    {'<circle cx="%.0f" cy="130" r="9" fill="none" stroke="#79c0ff" class="pulso"/>' % x if atual else ''}
    <text x="{x:.0f}" y="{ya - 22}" class="ano" fill="{cor}" text-anchor="middle">{ano}</text>
    <text x="{x:.0f}" y="{ya - 4}" class="t1" text-anchor="middle">{e(a)}</text>
    <text x="{x:.0f}" y="{ya + 12}" class="t2" text-anchor="middle">{e(b)}</text>
  </g>""")
    anim = " ".join(f".n{i} {{ animation: aparece .5s ease-out {0.2 + 0.18 * i:.2f}s both; }}" for i in range(n))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="236" viewBox="0 0 1000 236" role="img"
     aria-label="Trajetória de 2011 a 2026">
  <style>
    text {{ font-family: {FONTE}; }}
    .ano {{ font-size: 15px; font-weight: 800; }}
    .t1 {{ font-size: 12.5px; fill: #e6edf3; font-weight: 600; }}
    .t2 {{ font-size: 11.5px; fill: #8b949e; }}
    .linha {{ stroke-dasharray: 900; animation: traça 1.8s ease-out both; }}
    @keyframes traça {{ from {{ stroke-dashoffset: 900 }} to {{ stroke-dashoffset: 0 }} }}
    @keyframes aparece {{ from {{ opacity: 0 }} to {{ opacity: 1 }} }}
    .pulso {{ transform-box: fill-box; transform-origin: center; animation: pulso 2s ease-out infinite; }}
    @keyframes pulso {{ from {{ transform: scale(1); opacity: .9 }} to {{ transform: scale(2.6); opacity: 0 }} }}
    {anim}
  </style>
  <rect width="1000" height="236" rx="12" fill="#0d1117" stroke="#30363d"/>
  <line x1="{x0}" y1="130" x2="{x1}" y2="130" stroke="#58a6ff" stroke-width="2.5" class="linha"/>
  {"".join(nos)}
</svg>
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for nome, f in (("banner", banner), ("terminal", terminal), ("pilares", pilares), ("trajetoria", trajetoria)):
        (ASSETS / f"{nome}.svg").write_text(f(), encoding="utf-8")
        print("assets/%s.svg" % nome)


if __name__ == "__main__":
    main()
