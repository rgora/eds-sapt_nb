"""Arrange notebook cells into the same section layout as the CAMM lesson."""
from bs4 import BeautifulSoup


def themed_document(notebook_soup, panel, footer):
    page = BeautifulSoup('''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDS, SCS-MP2 and response SAPT(DFT): intermolecular scans</title>
<link rel="stylesheet" href="tutorial.css">
<script>window.MathJax={tex:{inlineMath:[['$','$'],['\\\\(','\\\\)']],displayMath:[['$$','$$'],['\\\\[','\\\\]']]},options:{skipHtmlTags:['script','noscript','style','textarea','pre','code']}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head><body><main class="tutorial"></main></body></html>''', 'html.parser')
    main = page.main
    top = page.new_tag('a', href='https://huckel.pl/teaching/#eds-sapt', attrs={'class':'teaching-link'})
    top.string = 'HUCKEL.PL · Teaching'
    main.append(top)
    fragment = BeautifulSoup(panel, 'html.parser')
    for style in fragment.find_all('style'):
        style.decompose()
    main.append(fragment)
    section = page.new_tag('section', attrs={'class':'lesson-section', 'id':'introduction'})
    main.append(section)
    for cell in list(notebook_soup.select('.jp-Cell')):
        for prompt in cell.select('.jp-InputPrompt,.jp-OutputPrompt'):
            prompt.decompose()
        if 'jp-MarkdownCell' in cell.get('class', []):
            heading = cell.find('h2')
            if heading and heading.get_text(strip=True)[:1].isdigit():
                number = heading.get_text(strip=True).split('.')[0]
                section = page.new_tag('section', attrs={'class':'lesson-section','id':'section-'+number})
                main.append(section)
            if cell.find('h1'):
                cell.find('h1').decompose()
        section.append(cell.extract())
    main.append(BeautifulSoup(footer, 'html.parser'))
    return page
