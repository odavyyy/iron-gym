# gera index.html: repete logo e links de WhatsApp sem copiar a mao
from urllib.parse import quote
def wa(msg): return 'https://wa.me/5567992425341?text=' + quote(msg)
VISITA = wa('Olá! Vi o site e quero agendar uma visita na Iron Gym.')
MENSAL = wa('Olá! Vi o site e quero saber o valor do Plano Mensal.')
SEMESTRAL = wa('Olá! Vi o site e quero saber o valor do Plano Semestral.')
ANUAL = wa('Olá! Vi o site e quero saber o valor do Plano Anual.')
MAPA = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote('Iron Gym, R. Honório João da Silva, 471, Centro, Naviraí - MS')
EXT = 'target="_blank" rel="noopener"'
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
SYM = '<path d="M636 40 700 112 636 184 572 112Z"/><path d="M500 215 572 287 492 372 626 506 800 332 736 296 672 374 604 306 708 202 764 174 884 294V360L626 634 398 406V332Z"/>'
IRON = 'M48 40H148V390H48ZM188 40H478L518 80V222L478 262L515 390H425L362 275H270V390H188ZM270 118V195H425V118ZM545 80 588 40H855L898 80V350L858 390H585L545 350ZM628 120V308H815V120ZM958 390V70L990 40H1048L1175 195V40H1260V390H1178L1045 228V390Z'
GYM = 'M435 473 450 458H555V485H472L465 492V555L472 560H530V540H505V515H558V575L545 588H450L435 573ZM578 458H612L640 505 668 458H702L655 533V588H625V533ZM722 588V458H755L795 510 835 458H868V588H838V505L795 560 752 505V588ZM58 517H372V537H58ZM935 517H1248V537H935Z'
def word(cls, red='#e8232f', grey='#a9adb3'):
    return f'<svg class="{cls}" viewBox="40 32 1228 564" aria-hidden="true"><path fill="{red}" fill-rule="evenodd" d="{IRON}"/><path fill="{grey}" d="{GYM}"/></svg>'
sym = f'<svg class="logo-sym" viewBox="390 34 502 606" aria-hidden="true" fill="currentColor">{SYM}</svg>'
LOGO = f'<a class="nav__logo logo" href="#top" aria-label="Iron Gym, início">{sym}{word("logo-word")}</a>'
def img(name, w, h, alt, extra='loading="lazy"'):
    import os
    s = f'<source media="(max-width: 639px)" srcset="img/{name}-m.webp">' if os.path.exists(f'img/{name}-m.webp') else ''
    return f'<picture>{s}<img src="img/{name}.webp" width="{w}" height="{h}" alt="{alt}" data-source="client" data-subject="{alt}" {extra}></picture>'

html = f'''<!doctype html>
<html lang="pt-BR" data-type="place" data-radius="sharp" data-buttons="block" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Iron Gym: academia de musculação em Naviraí - MS</title>
<meta name="description" content="Musculação e cardio no Centro de Naviraí, com aparelhos Cimerian e Lion. Agende uma visita grátis pelo WhatsApp.">
<meta property="og:type" content="website">
<meta property="og:title" content="Iron Gym: academia de musculação em Naviraí">
<meta property="og:description" content="Treinos em até 40 min. Agende sua visita grátis pelo WhatsApp.">
<meta property="og:image" content="share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0e0f11">
<!-- proposta: fora do Google ate a academia aprovar; apague esta linha na versao oficial -->
<meta name="robots" content="noindex">
<meta name="site-kind" content="other">
<meta name="page-type" content="place">
<meta name="page-kind" content="place">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@700&family=Outfit:wght@400..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/system.css">
<link rel="stylesheet" href="assets/ui/cards.css">
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/backgrounds/backgrounds.css">
<link rel="stylesheet" href="assets/layout/layout.css">
<link rel="stylesheet" href="assets/icons/icon.css">
<style>
/* cores tiradas da logo e do perfil da Iron Gym */
:root {{
  --p-bg: #0e0f11; --p-surface: #17191c; --p-ink: #f5f3f1; --p-muted: #a9adb3;
  --p-accent: #d71f2b; --p-accent-ink: #ffffff; --p-action: #d71f2b; --p-action-ink: #ffffff;
  --p-inv-bg: #f5f3f1; --p-inv-surface: #e2e1df; --p-inv-ink: #0e0f11; --p-inv-muted: #5b5b5c;
  --p-inv-accent: #d71f2b; --p-inv-accent-ink: #ffffff; --p-inv-action: #d71f2b; --p-inv-action-ink: #ffffff;
  --font-display: "Chakra Petch", system-ui, sans-serif;
  --font-text: "Outfit", system-ui, sans-serif;
  --display-weight: 700;
  --display-tracking: -0.01em;
}}
</style>
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>
<link rel="modulepreload" href="assets/moments/moments.js">
<link rel="modulepreload" href="assets/moments/lib.js">
<link rel="modulepreload" href="assets/moments/picture-develops/moment.js">
<link rel="stylesheet" href="site.css">
</head>
<body>
<!-- type: place | deal: nav-split, footer-columns, colour-band, block; planos em linhas com foto, trio de aparelhos; momento picture-develops em #visita -->
<header class="nav nav--split">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Pular para o conteúdo</a>
    {LOGO}
    <nav class="nav__links" aria-label="Principal">
      <div class="nav__item"><a class="nav__link" href="#planos">Planos</a></div>
      <div class="nav__item"><a class="nav__link" href="#estrutura">Estrutura</a></div>
      <div class="nav__item"><a class="nav__link" href="#equipe">Equipe</a></div>
      <div class="nav__item"><a class="nav__link" href="#visita">Visita</a></div>
    </nav>
    <div class="nav__actions"><a class="btn btn--primary" href="{VISITA}" {EXT}>Agendar visita grátis</a></div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
  </div>
</header>

<main id="top">
  <section class="hero hero--split" data-enter aria-labelledby="hero-h">
    <div class="wrap">
      <div class="hero-text grid hero-split">
        <div class="hero-copy span-6">
          <h1 id="hero-h">Academia de musculação em Naviraí</h1>
          <p class="t-lead">Treinos em até 40 min, no Centro. Segunda a sábado, a partir das 5h.</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="{VISITA}" {EXT}>Agendar visita grátis{ARROW}</a>
            <a class="btn btn--secondary" href="#planos">Ver os planos</a>
          </div>
          <dl class="hero-facts">
            <div><dt>Aparelhos</dt><dd>Cimerian e Lion</dd></div>
            <div><dt>Ambiente</dt><dd>Climatizado</dd></div>
            <div><dt>Horário</dt><dd>Manhã, tarde e noite</dd></div>
          </dl>
        </div>
        <div class="hero-visual frame frame--photo span-6 start-7">
          <picture><source media="(max-width: 639px)" srcset="img/esteira-sm-m.webp"><img class="frame__img" src="img/esteira.webp" width="1200" height="1500" alt="Esteira Lion na área de cardio da Iron Gym" data-source="client" data-subject="esteira na academia" fetchpriority="high"></picture>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="visita" data-place="visit" aria-labelledby="visita-h">
    <div class="wrap">
      <div class="section-head"><h2 id="visita-h">Horários e endereço da academia</h2></div>
      <div class="grid grid--top">
        <div class="visit visita-painel span-6">
          <address class="visit__address"><a class="link" href="{MAPA}" {EXT}>R. Honório João da Silva, 471<br>Centro, Naviraí - MS</a></address>
          <dl class="hours" data-tz="America/Campo_Grande"><dt>Segunda a sábado</dt><dd>5h às 11h<br>14h às 21h</dd></dl>
          <p>WhatsApp: <a class="link" href="{VISITA}" {EXT}>(67) 99242-5341</a></p>
          <p><a class="btn btn--secondary" href="{MAPA}" {EXT}>Ver como chegar</a></p>
        </div>
        <figure class="pl-photo span-6" style="--pl-r: 1.333" data-moment="picture-develops" data-moment-opts='{{"look":"film"}}'>{img("hack", 960, 1200, "Aparelho de agachamento Cimerian no salão de musculação")}</figure>
      </div>
    </div>
  </section>

  <section class="section g2m" id="planos" aria-labelledby="planos-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-6">
          <div class="section-head"><h2 id="planos-h">Planos da academia</h2><p>Escolha o plano e receba o valor pelo WhatsApp.</p></div>
          <ul class="planos">
            <li><h3>Plano mensal</h3><p>Acesso completo, sem compromisso longo.</p><a class="btn btn--secondary" href="{MENSAL}" {EXT}>Pedir valor do mensal</a></li>
            <li><h3>Plano semestral</h3><p>Seis meses de treino, com desconto progressivo.</p><a class="btn btn--secondary" href="{SEMESTRAL}" {EXT}>Pedir valor do semestral</a></li>
            <li><h3>Plano anual</h3><p>Melhor preço, com acompanhamento personalizado.</p><a class="btn btn--secondary" href="{ANUAL}" {EXT}>Pedir valor do anual</a></li>
          </ul>
        </div>
        <figure class="pl-photo pl-photo--end span-6 start-7 corte" style="--pl-r: 1">{img("halteres", 960, 1200, "Fileiras de halteres no suporte da Iron Gym")}</figure>
      </div>
    </div>
  </section>

  <section class="section" id="estrutura" aria-labelledby="estrutura-h">
    <div class="wrap">
      <div class="section-head"><h2 id="estrutura-h">Aparelhos Cimerian e Lion</h2><p>Musculação Cimerian e cardio Lion, em salão climatizado.</p></div>
      <div class="grid grid--top trio">
        <a class="foto span-4" href="#visita">{img("peitoral", 800, 1000, "Peck deck Cimerian de frente", "")}</a>
        <a class="foto span-4" href="#visita">{img("extensora", 800, 1000, "Cadeira extensora Cimerian ao lado do jardim interno", "")}</a>
        <a class="foto span-4" href="#visita">{img("bicicleta", 629, 786, "Bicicleta horizontal Lion na área de cardio", "")}</a>
      </div>
    </div>
  </section>

  <section class="section" id="equipe" aria-labelledby="equipe-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-6 stack-4 equipe-texto">
          <h2 id="equipe-h">Equipe que acompanha o treino</h2>
          <p class="t-lead">A Iron Gym abriu em dezembro de 2024, criada pelo casal Magda Duarte e Fabiano de Paula.</p>
          <p>Professores orientam a execução e acompanham a sua evolução.</p>
          <p><a class="link" href="#planos">Ver os três planos</a></p>
          <div class="duo">
            <a class="foto" href="#planos">{img("treino-supino", 480, 600, "Aluna fazendo supino inclinado com halteres")}</a>
            <a class="foto" href="#planos">{img("treino-passada", 340, 425, "Aluna subindo no step durante o treino")}</a>
          </div>
        </div>
        <figure class="pl-photo pl-photo--end span-6 start-7 corte" style="--pl-r: .882">{img("fundadores", 524, 594, "Casal fundador diante da logo na parede da Iron Gym")}</figure>
      </div>
    </div>
  </section>
</main>

<footer class="footer closing rodape" id="contato" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta close--word">
      <div class="section-head--split">
        <div><h2 id="close-h">Venha conhecer a academia</h2><p class="t-lead">A visita é grátis. Combine o dia pelo WhatsApp.</p></div>
        <a class="btn btn--primary" href="{VISITA}" {EXT}>Agendar visita grátis{ARROW}</a>
      </div>
      <div class="close__logo" aria-hidden="true">{sym}{word("close-wordmark")}</div>
    </div>
    <div class="closing__links">
      <div class="grid">
        <div class="span-6 stack-4">
          <address class="footer__address"><a href="{MAPA}" {EXT}>R. Honório João da Silva, 471<br>Centro, Naviraí - MS</a></address>
        </div>
        <div class="span-6 start-7 stack-4">
          <h3>Horário de funcionamento</h3>
          <dl class="hours" data-tz="America/Campo_Grande"><dt>Segunda a sábado</dt><dd>5h às 11h e 14h às 21h</dd></dl>
          <p><a class="link" href="https://www.instagram.com/irongymacademiadeferro/" {EXT}>Instagram da Iron Gym</a></p>
        </div>
      </div>
      <div class="footer__legal"><span>&copy; 2026 Iron Gym, Academia de Ferro</span></div>
    </div>
  </div>
</footer>

<nav class="actionbar" aria-label="Ações rápidas">
  <a class="btn btn--primary" href="{VISITA}" {EXT}>Agendar visita grátis</a>
</nav>

<script type="module" src="assets/system.js"></script>
<script type="module" src="assets/motion/motion.js"></script>
<script type="module" src="assets/layout/layout.js"></script>
</body>
</html>
'''
open('index.html', 'w', encoding='utf-8').write(html)
