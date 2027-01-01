"""Puts «checked by Claude» with the pictures of the steps under the items of a built checklist page.

add_evidence.py <built page> <evidence.json> <folder with the pictures> <out folder> [language or words file]

evidence.json: {"<number of the item>": {"ok": true, "text": "what was seen", "shots": [["picture name without extension", "caption"]]}}
The out folder gets index.html and shots/. The checkboxes are never touched: a tick is the person's own.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys

STYLE = '''.evidence{margin:6px 0 4px 32px;font-size:14px;color:var(--muted)}
.evidence b{color:var(--accent)} .evidence.waits b{color:var(--muted)}
.evidence ol{list-style:none;margin:8px 0 0;padding:0 0 6px;display:flex;gap:10px;overflow-x:auto}
.evidence li{flex:0 0 150px;font-size:12px;line-height:1.3}
.evidence li.wide{flex-basis:260px}
.evidence img{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:10px;margin-bottom:4px}
.evidence button{display:block;width:100%;padding:0;border:0;background:none;cursor:zoom-in;border-radius:10px}
.evidence button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
dialog{border:0;padding:0;background:none;max-width:100vw;max-height:100vh}
dialog img{max-width:96vw;max-height:94vh;border-radius:14px;display:block}
dialog::backdrop{background:rgba(0,0,0,.7)}
li:has(input:checked) > .evidence{display:none}
'''
VIEWER = '''<dialog id="shotView"><img alt=""></dialog><script>
(function(){var view=document.getElementById('shotView'),picture=view.querySelector('img');
document.querySelectorAll('.evidence button').forEach(function(button){button.addEventListener('click',function(){
var thumbnail=button.querySelector('img');picture.src=thumbnail.src;picture.alt=thumbnail.alt;view.showModal();});});
view.addEventListener('click',function(){view.close();});})();
</script>'''


def read_words(language_or_file):
    words_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_words.json')
    if os.path.isfile(language_or_file):
        words_path, language_or_file = language_or_file, None
    with open(words_path, encoding='utf-8') as words_file:
        words = json.load(words_file)
    words = words if language_or_file is None else words.get(language_or_file)
    if not words or 'evidence_checked' not in words:
        sys.exit('No words for the evidence: the keys evidence_checked, evidence_waits and evidence_open are needed')
    return words


def copy_picture(name, pictures_folder, shots_folder):
    """The picture as a light JPEG where the computer has `sips` (macOS), otherwise as it is. Returns the file name."""
    source = next((os.path.join(pictures_folder, name + ending) for ending in ('.png', '.jpg', '.jpeg')
                   if os.path.isfile(os.path.join(pictures_folder, name + ending))), None)
    if source is None:
        sys.exit(f'No picture «{name}» in {pictures_folder}')
    if source.endswith('.png') and shutil.which('sips'):
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '75', source, '--out', f'{shots_folder}/{name}.jpg'],
                       check=True, stdout=subprocess.DEVNULL)
        return f'{name}.jpg'
    shutil.copy(source, shots_folder)
    return os.path.basename(source)


def main():
    page_path, evidence_path, pictures_folder, out_folder = sys.argv[1:5]
    words = read_words(sys.argv[5] if len(sys.argv) > 5 else 'ru')
    with open(page_path, encoding='utf-8') as page_file:
        page = page_file.read()
    with open(evidence_path, encoding='utf-8') as evidence_file:
        evidence = json.load(evidence_file)
    shots_folder = os.path.join(out_folder, 'shots')
    os.makedirs(shots_folder, exist_ok=True)

    page = page.replace('</style>', STYLE + '</style>', 1)
    for item_number, item_evidence in evidence.items():
        picture_list_items = ''
        for name, caption, *picture_flags in item_evidence.get('shots', []):
            file_name = copy_picture(name, pictures_folder, shots_folder)
            caption = html.escape(caption)
            picture_list_items += (f'<li{" class=wide" if "wide" in picture_flags else ""}><button type="button" aria-label="{html.escape(words["evidence_open"])}: {caption}">'
                         f'<img src="shots/{file_name}" alt="{caption}" loading="lazy"></button>{caption}</li>')
        has_claude_passed_item = bool(item_evidence.get('ok'))
        evidence_html = (f'<div class="evidence{"" if has_claude_passed_item else " waits"}"><b>{html.escape(words["evidence_checked" if has_claude_passed_item else "evidence_waits"])}</b> '
                 f'{html.escape(item_evidence.get("text", ""))}' + (f'<ol>{picture_list_items}</ol>' if picture_list_items else '') + '</div>')
        page, labels_found_for_item = re.subn(rf'(<input type="checkbox" id="s{re.escape(item_number)}">.*?</label>)',
                               lambda checkbox_match: checkbox_match[1] + evidence_html, page, count=1, flags=re.S)
        if labels_found_for_item != 1:
            sys.exit(f'No item {item_number} on the page')
    page = page.replace('</body>', VIEWER + '</body>', 1)
    with open(os.path.join(out_folder, 'index.html'), 'w', encoding='utf-8') as out_file:
        out_file.write(page)
    print(f'{len(evidence)} items with evidence, {sum(bool(item_evidence.get("ok")) for item_evidence in evidence.values())} passed')


main()
