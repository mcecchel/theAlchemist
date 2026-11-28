# Costruisce le pagine autoportanti: inlinea css, js, font e immagini.
import re, base64, urllib.parse, pathlib, mimetypes

SRC = pathlib.Path(__file__).resolve().parent.parent
OUT = SRC / 'anteprima-singolo-file'
OUT.mkdir(exist_ok=True)

style = (SRC / 'css/style.css').read_text()
fonts = (SRC / 'css/fonts.css').read_text()
js    = (SRC / 'js/script.js').read_text()

def img_data_uri(path):
	file_path = SRC / path
	mime_type = mimetypes.guess_type(file_path.name)[0] or 'application/octet-stream'
	file_data = file_path.read_bytes()
	if mime_type == 'image/svg+xml':
		return 'data:image/svg+xml,' + urllib.parse.quote(file_data.decode('utf-8'), safe="")
	return f'data:{mime_type};base64,' + base64.b64encode(file_data).decode('ascii')


def build_page(output_page, source_page):
	html = (SRC / source_page).read_text()
	html = re.sub(r'<link rel="stylesheet" href="css/fonts\.css">\s*<link rel="stylesheet" href="css/style\.css">',
				  lambda m: f'<style>\n{fonts}\n{style}\n</style>', html)
	html = html.replace('<script src="js/script.js"></script>', f'<script>\n{js}\n</script>')
	for path in set(re.findall(r'src="(assets/img/[^"]+)"', html)):
		html = html.replace(f'src="{path}"', f'src="{img_data_uri(path)}"')

	output_path = OUT / output_page
	output_path.write_text(html)
	print(output_page, round(output_path.stat().st_size / 1024), 'KB')


pages = [
	('index.html', 'index.html'),
	('about.html', 'about.html'),
	('portfolio.html', 'portfolio-teaser.html'),
	('portfolio-teaser.html', 'portfolio-teaser.html'),
	('contatti.html', 'contatti.html'),
]

for output_page, source_page in pages:
	build_page(output_page, source_page)
