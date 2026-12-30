"""Builds the checklist page: build_check_page.py <list.md> <out.html> <template.html> "<localStorage key>" [language or words file]."""
import html
import json
import os
import re
import sys

def read_page_words(language_or_file):
    """The page's fixed words: a language of page_words.json, or a JSON file with the same keys for any other language."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_words.json'), encoding='utf-8') as words_file:
        words_by_language = json.load(words_file)
    if language_or_file in words_by_language:
        return words_by_language[language_or_file]
    if not os.path.isfile(language_or_file):
        sys.exit(f'No words for «{language_or_file}»: write a JSON file with the keys of "en" in page_words.json and pass its path')
    with open(language_or_file, encoding='utf-8') as words_file:
        page_words = json.load(words_file)
    missing_keys = words_by_language['en'].keys() - page_words.keys()
    if missing_keys:
        sys.exit(f'{language_or_file} has no words for: {", ".join(sorted(missing_keys))}')
    return page_words


page_words = read_page_words(sys.argv[5] if len(sys.argv) > 5 else 'ru')
ACTION_LABEL = page_words['action']
EXPECTATION_LABEL = page_words['expectation']
# The marks of risk, the highest first, each with its meaning.
RISKS = page_words['risks']


def format_inline_markup(markdown_fragment):
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', html.escape(markdown_fragment, quote=False))


def parse_checklist(markdown_text):
    title = ''
    note_lines = []
    sections = []
    current_item = None
    current_field_label = None
    for line_number, line in enumerate(markdown_text.split('\n'), start=1):
        stripped_line = line.strip()
        if not stripped_line:
            continue
        item_match = re.match(r'\d+\.\s+(.*)$', line)
        field_match = re.match(rf'({re.escape(ACTION_LABEL)}|{re.escape(EXPECTATION_LABEL)}):\s*(.*)$', stripped_line)
        if line.startswith('# ') and not title:
            title = line[2:].strip()
        elif line.startswith('## '):
            sections.append({'title': line[3:].strip(), 'items': []})
            current_item = current_field_label = None
        elif item_match and sections:
            risk_match = re.match('(' + '|'.join(map(re.escape, RISKS)) + r')\s+(.*)$', item_match.group(1).strip())
            risk, heading = risk_match.groups() if risk_match else (None, item_match.group(1).strip())
            current_item = {'risk': risk, 'heading': heading, 'fields': {}}
            sections[-1]['items'].append(current_item)
            current_field_label = None
        elif current_item and line[0].isspace() and field_match:
            current_field_label = field_match.group(1)
            if current_field_label in current_item['fields']:
                sys.exit(f'Line {line_number}: item «{current_item["heading"]}» has two «{current_field_label}:» lines')
            current_item['fields'][current_field_label] = field_match.group(2)
        elif current_field_label and line[0].isspace():
            current_item['fields'][current_field_label] += ' ' + stripped_line
        elif title and not sections:
            note_lines.append(stripped_line)
        else:
            sys.exit(f'Line {line_number} is not part of the list shape: {stripped_line}')
    if not title:
        sys.exit('The list has no «# Title» line')
    if not any(section['items'] for section in sections):
        sys.exit('The list has no items')
    for section in sections:
        for item in section['items']:
            for label in (ACTION_LABEL, EXPECTATION_LABEL):
                if not item['fields'].get(label, '').strip():
                    sys.exit(f'Item «{item["heading"]}» in section «{section["title"]}» has no «{label}:» text')
    items = [item for section in sections for item in section['items']]
    unmarked_headings = [item['heading'] for item in items if not item['risk']]
    if unmarked_headings and len(unmarked_headings) < len(items):
        sys.exit('Some items have a mark of risk and these have none: ' + '; '.join(unmarked_headings))
    return title, ' '.join(note_lines), sections


def render_risk_mark(risk):
    if not risk:
        return ''
    meaning = html.escape(RISKS[risk])
    return f'<span class="risk" role="img" aria-label="{meaning}" title="{meaning}">{risk}</span> '


def render_risk_legend(sections):
    if not any(item['risk'] for section in sections for item in section['items']):
        return ''
    legend_rows = ''.join(f'<li><span aria-hidden="true">{risk}</span> {html.escape(meaning)}</li>' for risk, meaning in RISKS.items())
    return f'<ul class="risks">{legend_rows}</ul>'


def render_sections(sections):
    rendered_sections = []
    item_count = 0
    for section in sections:
        item_rows = []
        for item in section['items']:
            item_count += 1
            field_blocks = ''.join(
                f'<div><b>{label}:</b> {format_inline_markup(item["fields"][label])}</div>'
                for label in (ACTION_LABEL, EXPECTATION_LABEL)
            )
            item_rows.append(
                f'<li><label><input type="checkbox" id="s{item_count}"><span>'
                f'<div class="item-heading">{render_risk_mark(item["risk"])}{format_inline_markup(item["heading"])}</div>'
                f'<div class="item-fields">{field_blocks}</div></span></label></li>'
            )
        rendered_sections.append('\n'.join([f'<h2>{format_inline_markup(section["title"])}</h2>', '<ul>', *item_rows, '</ul>']))
    return '\n\n'.join(rendered_sections), item_count


def build_check_page():
    if len(sys.argv) not in (5, 6):
        sys.exit(__doc__)
    list_path, page_path, template_path, storage_key = sys.argv[1:5]
    with open(list_path, encoding='utf-8') as list_file:
        title, note, sections = parse_checklist(list_file.read())
    sections_html, item_count = render_sections(sections)
    checked_progress_html = html.escape(page_words['checked_progress'])
    for counter_placeholder, element_id in (('{checked}', 'checkedCount'), ('{total}', 'checkboxCount')):
        tag = 'b' if element_id == 'checkedCount' else 'span'
        checked_progress_html = checked_progress_html.replace(counter_placeholder, f'<{tag} id="{element_id}">0</{tag}>')
    button_words = {key: page_words[key] for key in ('expand', 'collapse')}
    placeholder_values = {
        'LANG': page_words['lang'],
        'DIR': page_words['dir'],
        'CHECKED_PROGRESS': checked_progress_html,
        'BUTTON_WORDS': json.dumps(button_words, ensure_ascii=False).replace('</', '<\\/'),
        'TITLE': html.escape(title, quote=False),
        'NOTE': format_inline_markup(note),
        'RISK_LEGEND': render_risk_legend(sections),
        'SECTIONS': sections_html,
        'STORAGE_KEY': json.dumps(storage_key, ensure_ascii=False)[1:-1].replace("'", "\\'").replace('</', '<\\/'),
    }
    with open(template_path, encoding='utf-8') as template_file:
        template = template_file.read()
    page = re.sub(r'\{\{(TITLE|NOTE|RISK_LEGEND|SECTIONS|STORAGE_KEY|LANG|DIR|CHECKED_PROGRESS|BUTTON_WORDS)\}\}', lambda match: placeholder_values[match.group(1)], template)
    with open(page_path, 'w', encoding='utf-8') as page_file:
        page_file.write(page)
    print(f'{item_count} items in {len(sections)} sections: {page_path}')


if __name__ == '__main__':
    build_check_page()
