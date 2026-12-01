# site-edu-hacks

Site do Edu Hacks — venda de pacotes para Township, Royal Match, Gardenscapes
e Homescapes. Publicado em **https://edupacotes.com.br** (document root
`/home2/edua8241/edupacotes.com.br` na HostGator, que puxa deste repositório).

## O que tem aqui

| Caminho | O que é |
|---|---|
| `index.html` | Home, com a lista dos 86 pacotes |
| `township-hack.html`, `royal-match.html`, `gardenscapes.html`, `homescapes.html` | Páginas de pacotes por jogo |
| `township-notas.html`, `township-dinheiro-infinito.html` | Páginas de SEO de Township |
| `privacidade.html`, `termos.html` | Páginas legais |
| `noticias.html` | Hub de notícias |
| `noticias-<jogo>.html` | Índice de notícias por jogo |
| `post-<slug>.html` | Páginas de notícia (geradas) |
| `assets/estilo.css`, `assets/app.js` | Visual e scripts de todas as páginas |
| `img/` | Favicon, capa e prints de depoimentos |
| `sitemap.xml`, `robots.txt` | SEO |
| `noticias.json` | **Banco de notícias — a fonte da verdade** |
| `gen/*.py` | Gerador das páginas de notícia |

## Como publicar uma notícia

Tudo que muda é o `noticias.json`. Depois de acrescentar o registro novo:

```
python3 gen/gerar_noticias.py
```

O script reconstrói o hub, os índices por jogo, as páginas de post e o
`sitemap.xml`. Ele espera o site em `/home/claude/site` e os `.py` em
`/home/claude/gen` — o procedimento completo está no doc
`claude/noticias/COMO-PUBLICAR.md` do projeto "Site Edu Hacks" no Claude.

Os `.py` e o `noticias.json` ficam versionados aqui, mas não precisam ser
servidos ao visitante.

## Imagens que ainda faltam

`img/depoimento-2`, `img/depoimento-5` e os quatro ícones de jogo
(`img/jogo-township.jpg`, `jogo-royal-match.jpg`, `jogo-gardenscapes.jpg`,
`jogo-homescapes.jpg`). O `app.js` esconde sozinho a imagem que não existe,
então o site não quebra.
