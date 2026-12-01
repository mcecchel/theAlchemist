#!/usr/bin/env python3
"""
Genera le pagine HTML da template e contenuto.
Riduce la duplicazione tra le pagine mantenendo una sorgente di verità unica.
"""

import json
import html as htmllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS_FILE = ROOT / 'data' / 'projects.json'

PROFILE_LABEL = {'dev': 'Developer', 'design': 'Designer'}
ORIGIN_LABEL = {'professionale': 'Professionale', 'scolastico': 'Scolastico', 'personale': 'Personale'}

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
		'desc': 'Progetti di Marianna Cecchelli: software, sistemi e siti web, brand identity, packaging e interfacce.',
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


def render_page(base_template, page_name, meta, content_name=None, tokens=None):
	content_file = ROOT / 'templates' / f'{content_name or Path(page_name).stem}_content.html'
	if not content_file.exists():
		print(f'⚠ {content_file} non trovato, salto {page_name}')
		return None

	content = content_file.read_text()
	for key, value in (tokens or {}).items():
		content = content.replace('{{' + key + '}}', value)
	html = base_template.replace('{{PAGE_TITLE}}', meta['title'])
	html = html.replace('{{PAGE_DESC}}', meta['desc'])
	html = html.replace('{{CONTENT}}', content)
	html = mark_current_nav_link(html, page_name)
	return WARNING_TEMPLATE.replace('{nome}', Path(page_name).stem) + html


def esc(text):
	return htmllib.escape(text or '', quote=True)


def load_projects():
	data = json.loads(PROJECTS_FILE.read_text(encoding='utf-8'))
	return [p for p in data['projects'] if not p.get('draft')]


def project_page(project):
	return f"progetto-{project['slug']}.html"


def cover_html(project, wrapper_class):
	ribbon = f'<span class="work-ribbon">{esc(project["discipline"])}</span>' if project.get('discipline') else ''
	image = ''
	if project.get('cover'):
		image = f'<img src="{esc(project["cover"])}" alt="Anteprima di {esc(project["title"])}" loading="lazy">'
	return f'<div class="{wrapper_class}">{ribbon}{image}</div>'


def card_html(project):
	credit = f'\n\t\t\t\t\t\t<p class="work-credit">{esc(project["credit"])}</p>' if project.get('credit') else ''
	tag = f'<div class="work-tags"><span>{esc(project["tag"])}</span></div>' if project.get('tag') else ''
	return f'''\t\t\t<article class="work-card" data-profile="{esc(project["profile"])}" data-origin="{esc(project["origin"])}" data-reveal>
\t\t\t\t{cover_html(project, "work-media")}
\t\t\t\t<div class="work-body">
\t\t\t\t\t{tag}
\t\t\t\t\t<h3><a class="work-card-link" href="{project_page(project)}">{esc(project["title"])}</a></h3>
\t\t\t\t\t<div class="work-copy">
\t\t\t\t\t\t<p class="work-text">{esc(project["summary"])}</p>{credit}
\t\t\t\t\t</div>
\t\t\t\t\t<p class="work-stack">{esc(project["stack"])}</p>
\t\t\t\t</div>
\t\t\t</article>
'''


def project_tokens(project, previous, following):
	meta_parts = [PROFILE_LABEL.get(project['profile'], ''), ORIGIN_LABEL.get(project['origin'], ''), project.get('discipline', '')]
	facts = [
		('Profilo', PROFILE_LABEL.get(project['profile'], '')),
		('Tipo', ORIGIN_LABEL.get(project['origin'], '')),
		('Ambito', project.get('discipline', '')),
		('Ruolo', project.get('role', '')),
		('Periodo', project.get('period', '')),
		('Crediti', project.get('credit', '')),
		('Stack' if project['profile'] == 'dev' else 'Discipline', project.get('stack', '')),
	]
	facts_html = '<dl class="project-facts">\n' + ''.join(
		f'\t\t\t<div><dt>{label}</dt><dd>{esc(value)}</dd></div>\n' for label, value in facts if value
	) + '\t\t</dl>'
	links = project.get('links') or []
	links_html = ''
	if links:
		links_html = '<div class="project-links">\n' + ''.join(
			f'\t\t\t<a class="btn" href="{esc(link["url"])}" target="_blank" rel="noopener">{esc(link["label"])} ↗</a>\n' for link in links
		) + '\t\t</div>'
	body_html = '\n'.join(f'\t\t\t<p>{esc(paragraph)}</p>' for paragraph in project.get('body', []))
	gallery = project.get('gallery') or []
	gallery_html = ''
	if gallery:
		gallery_html = '<div class="project-gallery">\n' + ''.join(
			f'\t\t\t<figure class="work-media"><img src="{esc(src)}" alt="Immagine del progetto {esc(project["title"])}" loading="lazy"></figure>\n' for src in gallery
		) + '\t\t</div>'
	nav_parts = []
	if previous:
		nav_parts.append(f'\t\t<a class="project-nav-prev" href="{project_page(previous)}"><span>Precedente</span>{esc(previous["title"])}</a>')
	if following:
		nav_parts.append(f'\t\t<a class="project-nav-next" href="{project_page(following)}"><span>Successivo</span>{esc(following["title"])}</a>')
	return {
		'META': esc(' · '.join(part for part in meta_parts if part)),
		'TITLE': esc(project['title']),
		'SUMMARY': esc(project['summary']),
		'PROFILE': esc(project['profile']),
		'COVER': '\t\t\t' + cover_html(project, 'work-media project-cover'),
		'BODY': body_html,
		'FACTS': '\t\t' + facts_html,
		'LINKS': ('\t\t' + links_html) if links_html else '',
		'GALLERY': ('\t\t' + gallery_html) if gallery_html else '',
		'NAV': '\n'.join(nav_parts),
	}


def generate_pages():
	base_template = (ROOT / 'templates' / 'base.html').read_text()
	
	projects = load_projects()
	cards = '\n'.join(card_html(p) for p in projects)

	for page_name, meta in PAGES.items():
		tokens = {'PROJECT_CARDS': cards} if page_name == 'portfolio.html' else None
		html = render_page(base_template, page_name, meta, tokens=tokens)
		if html is None:
			continue
		(ROOT / page_name).write_text(html)
		print(f'✓ {page_name}')

	for index, project in enumerate(projects):
		previous = projects[index - 1] if index > 0 else None
		following = projects[index + 1] if index < len(projects) - 1 else None
		page_name = project_page(project)
		meta = {'title': f"{project['title']} — Marianna Cecchelli", 'desc': project['summary']}
		html = render_page(base_template, page_name, meta, content_name='project', tokens=project_tokens(project, previous, following))
		(ROOT / page_name).write_text(html)
		print(f'✓ {page_name}')

if __name__ == '__main__':
	generate_pages()
	print('\n✅ Pagine HTML generate da template.')
