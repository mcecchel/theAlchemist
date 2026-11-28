#!/usr/bin/env python3
"""
Genera le pagine HTML da template e contenuto.
Riduce la duplicazione tra le pagine mantenendo una sorgente di verità unica.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Metadati per ogni pagina
PAGES = {
	'index.html': {
		'title': 'Marianna Cecchelli — Software Developer & Visual Designer',
		'desc': 'Portfolio di Marianna Cecchelli — Software Developer & Visual Designer. Firenze.',
	},
	'about.html': {
		'title': 'About — Marianna Cecchelli',
		'desc': 'Percorso, formazione, competenze ed esperienze di Marianna Cecchelli — Software Developer & Visual Designer.',
	},
	'portfolio.html': {
		'title': 'Portfolio — Marianna Cecchelli',
		'desc': 'Progetti di Marianna Cecchelli: sviluppo  e software, brand identity, WordPress & strategy, video.',
	},
	'contatti.html': {
		'title': 'Contatti — Marianna Cecchelli',
		'desc': 'Contatti di Marianna Cecchelli — Software Developer & Visual Designer, Firenze.',
	},
}

WARNING_TEMPLATE = '<!-- AVVERTENZA: questo file è GENERATO AUTOMATICAMENTE da generate_pages.py\n     NON MODIFICARE: le tue modifiche verranno sovrascritte.\n     Modifica invece templates/{nome}_content.html -->\n'


def mark_current_nav_link(html, page_name):
	"""Aggiunge lo stato attivo solo al link principale della navigazione."""
	nav_link = f'<nav class="nav" id="site-nav">\n\t\t<a href="{page_name}"'
	current_link = f'<nav class="nav" id="site-nav">\n\t\t<a href="{page_name}" class="is-current"'
	return html.replace(nav_link, current_link)


def render_page(base_template, page_name, meta):
	content_file = ROOT / 'templates' / f'{Path(page_name).stem}_content.html'
	if not content_file.exists():
		print(f'⚠ {content_file} non trovato, salto {page_name}')
		return None

	content = content_file.read_text()
	html = base_template.replace('{{PAGE_TITLE}}', meta['title'])
	html = html.replace('{{PAGE_DESC}}', meta['desc'])
	html = html.replace('{{CONTENT}}', content)
	html = mark_current_nav_link(html, page_name)
	return WARNING_TEMPLATE.replace('{nome}', Path(page_name).stem) + html


def generate_pages():
	base_template = (ROOT / 'templates' / 'base.html').read_text()
	
	for page_name, meta in PAGES.items():
		html = render_page(base_template, page_name, meta)
		if html is None:
			continue
		(ROOT / page_name).write_text(html)
		print(f'✓ {page_name}')

if __name__ == '__main__':
	generate_pages()
	print('\n✅ Pagine HTML generate da template.')
