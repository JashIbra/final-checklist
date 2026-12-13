"""Builds the checklist page: build_check_page.py <list.md> <out.html> <template.html> "<localStorage key>"."""
import html
import json
import re
import sys

ACTION_LABEL = 'Сделать'
EXPECTATION_LABEL = 'Ожидается'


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
        field_match = re.match(rf'({ACTION_LABEL}|{EXPECTATION_LABEL}):\s*(.*)$', stripped_line)
        if line.startswith('# ') and not title:
            title = line[2:].strip()
        elif line.startswith('## '):
            sections.append({'title': line[3:].strip(), 'items': []})
            current_item = current_field_label = None
        elif item_match and sections:
            current_item = {'heading': item_match.group(1).strip(), 'fields': {}}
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
    return title, ' '.join(note_lines), sections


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
                f'<div class="item-heading">{format_inline_markup(item["heading"])}</div>'
                f'<div class="item-fields">{field_blocks}</div></span></label></li>'
            )
        rendered_sections.append('\n'.join([f'<h2>{format_inline_markup(section["title"])}</h2>', '<ul>', *item_rows, '</ul>']))
    return '\n\n'.join(rendered_sections), item_count


def build_check_page():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    list_path, page_path, template_path, storage_key = sys.argv[1:]
    with open(list_path, encoding='utf-8') as list_file:
        title, note, sections = parse_checklist(list_file.read())
    sections_html, item_count = render_sections(sections)
    placeholder_values = {
        'TITLE': html.escape(title, quote=False),
        'NOTE': format_inline_markup(note),
        'SECTIONS': sections_html,
        'STORAGE_KEY': json.dumps(storage_key, ensure_ascii=False)[1:-1].replace("'", "\\'").replace('</', '<\\/'),
    }
    with open(template_path, encoding='utf-8') as template_file:
        template = template_file.read()
    page = re.sub(r'\{\{(TITLE|NOTE|SECTIONS|STORAGE_KEY)\}\}', lambda match: placeholder_values[match.group(1)], template)
    with open(page_path, 'w', encoding='utf-8') as page_file:
        page_file.write(page)
    print(f'{item_count} items in {len(sections)} sections: {page_path}')


if __name__ == '__main__':
    build_check_page()
