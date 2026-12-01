/* ============================================================
   EDU HACKS — script único do site
   ------------------------------------------------------------
   Os links de WhatsApp ficam ESCRITOS NO HTML, um por jogo:

     Township      https://eduhacks.s.gy/RtPGKl
     Homescapes    https://eduhacks.s.gy/f3UKUn
     Gardenscapes  https://eduhacks.s.gy/evzJ7t
     Royal Match   https://eduhacks.s.gy/5xDViB

   Este script NÃO mexe em href de WhatsApp. Para trocar um link,
   troque no HTML (ou no WPP_JOGOS do base.py, que regera tudo).
   Assim a separação por jogo e a contagem de cliques dos
   encurtadores nunca se perdem.
   ============================================================ */

(function () {
  'use strict';

  /* ---------- 2. Menu no celular ---------- */
  function menu() {
    var b = document.querySelector('.burger');
    var n = document.querySelector('.nav');
    if (!b || !n) return;
    b.addEventListener('click', function () {
      var aberto = n.classList.toggle('abre');
      b.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
    n.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        n.classList.remove('abre');
        b.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* ---------- 3. Revelação suave no scroll ---------- */
  function revela() {
    var itens = document.querySelectorAll('.rev');
    if (!('IntersectionObserver' in window)) {
      for (var i = 0; i < itens.length; i++) itens[i].classList.add('on');
      return;
    }
    var obs = new IntersectionObserver(function (ent) {
      ent.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('on'); obs.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    for (var j = 0; j < itens.length; j++) obs.observe(itens[j]);
  }

  /* ---------- 4. Categorias de pacote que abrem e fecham ---------- */
  function categorias() {
    var cabs = document.querySelectorAll('.cat-cab');
    var celular = window.matchMedia('(max-width:760px)').matches;
    for (var i = 0; i < cabs.length; i++) {
      var cab = cabs[i];
      var corpo = cab.nextElementSibling;
      if (!corpo) continue;
      /* no celular deixa só as duas primeiras abertas, pra lista não ficar quilométrica */
      var fecha = celular && i > 1;
      cab.setAttribute('aria-expanded', fecha ? 'false' : 'true');
      if (fecha) corpo.hidden = true;

      cab.addEventListener('click', function () {
        var c = this.nextElementSibling;
        var aberto = this.getAttribute('aria-expanded') === 'true';
        this.setAttribute('aria-expanded', aberto ? 'false' : 'true');
        if (c) c.hidden = aberto;
      });
    }
  }

  /* ---------- 5. Seletor de jogos ---------- */
  function seletor() {
    var btns = document.querySelectorAll('.jogo[data-alvo]');
    for (var i = 0; i < btns.length; i++) {
      btns[i].addEventListener('click', function () {
        var destino = document.querySelector(this.getAttribute('data-alvo'));
        if (!destino) return;
        var todos = document.querySelectorAll('.jogo[data-alvo]');
        for (var k = 0; k < todos.length; k++) todos[k].classList.remove('sel');
        this.classList.add('sel');
        /* garante que as categorias estejam visíveis antes de rolar */
        var cabs = destino.querySelectorAll('.cat-cab');
        for (var j = 0; j < cabs.length && j < 2; j++) {
          cabs[j].setAttribute('aria-expanded', 'true');
          if (cabs[j].nextElementSibling) cabs[j].nextElementSibling.hidden = false;
        }
        destino.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    }
  }

  /* ---------- 6. Imagens que ainda não foram enviadas ----------
     Se o arquivo não existir na pasta img/, o espaço é removido em vez de
     ficar um buraco na página. Quando você subir as imagens, elas aparecem
     sozinhas, sem mexer em nada. */
  function quebrada(img) {
    return img.complete && img.naturalWidth === 0;
  }

  function cuida(seletor, acao) {
    var l = document.querySelectorAll(seletor);
    for (var i = 0; i < l.length; i++) {
      (function (img) {
        if (quebrada(img)) { acao(img); return; }
        img.addEventListener('error', function () { acao(img); });
      })(l[i]);
    }
  }

  function fotos() {
    /* ícone do jogo: some e fica o emoji */
    cuida('.jogo-ic img', function (img) { img.remove(); });
    /* banner opcional: some o bloco inteiro */
    cuida('.foto img', function (img) { if (img.parentNode) img.parentNode.remove(); });
    /* depoimento: some o card. Se não sobrar nenhum, some a grade e a linha
       que promete os prints — mas o título e o botão continuam na página.
       Quando os prints forem enviados para img/, voltam sozinhos. */
    cuida('.dep img', function (img) {
      var fig = img.closest ? img.closest('.dep') : img.parentNode;
      var grade = fig && fig.parentNode;
      if (fig) fig.remove();
      if (grade && grade.children.length === 0) {
        var sec = grade.closest ? grade.closest('section') : null;
        if (sec) {
          var linha = sec.querySelector('.lead');
          if (linha) linha.remove();
        }
        grade.remove();
      }
    });
  }

  function iniciar() {
    menu(); revela(); categorias(); seletor(); fotos();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', iniciar);
  } else { iniciar(); }
})();
