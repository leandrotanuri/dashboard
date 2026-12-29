"""Renderiza cada elemento [data-arte] de um HTML em PNG e acusa problemas.

Uso: python3 tools/render_criativos.py output/criativos/<pasta>/artes.html
Saida: um PNG por arte, na mesma pasta. Codigo 1 se achar texto cortado ou letra pequena.
"""
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

LETRA_MINIMA = 26  # px, em peca de 1080 de largura

CHECAGEM = """(arte) => {
  const a = arte.getBoundingClientRect(), erros = [];
  const w = document.createTreeWalker(arte, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const t = w.currentNode.textContent.trim();
    if (!t) continue;
    const el = w.currentNode.parentElement, cs = getComputedStyle(el);
    if (['SCRIPT', 'STYLE'].includes(el.tagName) || cs.visibility === 'hidden') continue;
    const r = document.createRange(); r.selectNodeContents(w.currentNode);
    const b = r.getBoundingClientRect();
    if (!b.width) continue;
    const nome = t.slice(0, 40);
    if (b.left < a.left - 1 || b.right > a.right + 1 || b.top < a.top - 1 || b.bottom > a.bottom + 1)
      erros.push('texto fora da arte: ' + nome);
    if (!el.closest('svg') && parseFloat(cs.fontSize) < %d)
      erros.push('letra pequena (' + cs.fontSize + '): ' + nome);
  }
  for (const i of arte.querySelectorAll('img'))
    if (!i.complete || !i.naturalWidth) erros.push('imagem nao carregou: ' + i.getAttribute('src'));
  return erros;
}""" % LETRA_MINIMA


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    html = Path(sys.argv[1]).resolve()
    if not html.is_file():
        print(f"Arquivo nao encontrado: {html}")
        return 2
    problemas = 0
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pag = nav.new_page(viewport={"width": 1400, "height": 2000})
        pag.goto(html.as_uri(), wait_until="load")
        pag.evaluate("document.fonts.ready.then(() => true)")
        artes = pag.query_selector_all("[data-arte]")
        if not artes:
            print("Nenhum elemento com data-arte no HTML.")
            return 1
        for arte in artes:
            nome = re.sub(r"[^\w-]+", "-", arte.get_attribute("data-arte") or "arte")
            caixa = arte.bounding_box()
            arte.screenshot(path=str(html.parent / f"{nome}.png"))
            print(f"{nome}.png  {caixa['width']:.0f}x{caixa['height']:.0f}")
            for erro in arte.evaluate(CHECAGEM):
                problemas += 1
                print(f"  ERRO {erro}")
        nav.close()
    print("TUDO CERTO" if not problemas else f"{problemas} problema(s)")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
