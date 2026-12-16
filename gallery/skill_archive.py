"""Build the single installable skill from the validated development resources."""
from collections import defaultdict
from pathlib import PurePosixPath
import posixpath
import re
import unicodedata
from urllib.parse import unquote, urlsplit

import yaml

from package_resources import INLINE_NOTE, map_markdown_links

INDEX = 'references/catalogo-v1.yaml'
STYLE_CARDS = 'references/schede-stile.md'
GROUP_SIZE = 4
MAX_FILES = 100
DOCUMENTS = {'.md', '.yaml'}
IMAGES = {'.png', '.jpg', '.jpeg'}
SCRIPT_REFERENCE = re.compile(
    rb'apply_logo\.py|scripts/|^\s*(?:```|~~~)\s*(?:sh|bash|python\d*|javascript|js)\b',
    re.IGNORECASE | re.MULTILINE,
)


def dump(value):
    return yaml.safe_dump(value, allow_unicode=True, sort_keys=False, width=100).encode()


def relative(source, name):
    return posixpath.normpath(posixpath.join(posixpath.dirname(source), name))


def relocate(value, source, files, studies):
    """Preserve the profile verbatim except for paths affected by moving it."""
    def note(match):
        name = match.group()
        path = name if name.startswith('references/') else relative(source, name)
        if path not in files:
            raise ValueError(f'Unresolved study in {source}: {path}')
        return studies.archive_url(studies.root / path)

    if isinstance(value, dict):
        return {key: ([relative(source, p) for p in item] if key == 'Approved Image Inputs'
                      else relocate(item, source, files, studies))
                for key, item in value.items()}
    if isinstance(value, list):
        return [relocate(item, source, files, studies) for item in value]
    if isinstance(value, str) and not value.startswith(('https://', 'http://')):
        return INLINE_NOTE.sub(note, value)
    return value


def compact(files, studies):
    catalog = yaml.safe_load(files[INDEX])
    blocks = defaultdict(dict)
    counts = defaultdict(int)
    for style in catalog['styles']:
        family = style['family']
        name = f'references/{family}-{counts[family] // GROUP_SIZE + 1:02}.yaml'
        counts[family] += 1
        source = style['profile']
        doc = yaml.safe_load(files[source])
        library = doc.get('Composition Library')
        if isinstance(library, str):
            # A companion can have its own relative paths. Resolve those first.
            path = relative(source, doc.pop('Composition Library'))
            companion = yaml.safe_load(files[path])['Composition Library']
            doc = relocate(doc, source, files, studies)
            doc['Composition Library'] = relocate(companion, path, files, studies)
        else:
            doc = relocate(doc, source, files, studies)
        blocks[name][style['id']] = doc
        style['profile'] = name

    # Only the guides, interface metadata and operational assets are installed.
    # Research notes remain available through their byte-verified GitHub links.
    notes = {p.relative_to(studies.root).as_posix() for p in studies.externalized}
    out = {p: raw for p, raw in files.items()
           if p == 'agents/openai.yaml' or studies.root / p in studies.runtime
           or (p.endswith('.md') and p not in notes and not p.startswith('references/styles/'))}
    catalog['schema_version'] = '2.0'
    catalog['profile_lookup'] = 'Apri profile dalla cartella della skill e leggi la sezione con la chiave id dello stile.'
    out[INDEX] = dump(catalog)
    for name, block in blocks.items():
        if name in out:
            raise ValueError(f'Conflicting file name: {name}')
        out[name] = dump(block)
    validate(out)
    return out


def label(value):
    return ''.join(c for c in unicodedata.normalize('NFD', value) if not unicodedata.combining(c))


def validate_style_cards(files, styles):
    """Keep the short selection guide aligned with the actual shipping catalog."""
    rows = [line.strip() for line in files.get(STYLE_CARDS, b'').decode().splitlines()
            if line.lstrip().startswith('|')]
    identifiers = []
    for row in rows[2:]:  # Skip the Markdown table header and separator.
        fields = [cell.strip() for cell in row.strip('|').split('|')]
        if len(fields) != 3 or not all(fields):
            raise ValueError(f'Incomplete style card: {row}')
        identifiers.append(fields[0])
    if identifiers != [style['id'] for style in styles]:
        raise ValueError('Style cards must match the catalog IDs and order')


def validate(files):
    if len(files) > MAX_FILES:
        raise ValueError(f'Gemini accepts at most {MAX_FILES} files, got {len(files)}')
    if sum(map(len, files.values())) > 100_000_000 or len(files['SKILL.md']) > 10_000_000:
        raise ValueError('Gemini upload size exceeded')
    meta = yaml.safe_load(files['SKILL.md'].decode().split('---', 2)[1])
    if meta['name'] != 'quote-card-designer' or not 0 < len(meta['description'].strip()) <= 200:
        raise ValueError('Invalid skill name or description for the shared archive')
    for name, raw in files.items():
        if '\\' in name or any(not part or part.startswith('.') for part in name.split('/')):
            raise ValueError(f'Unsafe archive path: {name}')
        suffix = PurePosixPath(name).suffix.lower()
        if suffix not in DOCUMENTS | IMAGES:
            raise ValueError(f'Only reference documents and images can be packaged: {name}')
        if suffix in DOCUMENTS and (raw.startswith(b'#!') or SCRIPT_REFERENCE.search(raw)):
            raise ValueError(f'Unexpected script or reference to executable code: {name}')
        if name.endswith('.md'):
            def check(target):
                url = urlsplit(target)
                if not url.scheme and not url.netloc and url.path and relative(name, unquote(url.path)) not in files:
                    raise ValueError(f'Broken link in {name}: {target}')
                return target
            map_markdown_links(raw.decode(), check)

    blocks = {}
    styles = yaml.safe_load(files[INDEX])['styles']
    validate_style_cards(files, styles)
    for style in styles:
        path = style['profile']
        if path not in blocks:
            blocks[path] = yaml.safe_load(files[path])
        doc = blocks[path][style['id']]
        design = doc['Design Style']
        if label(design['Name']) != label(style['name']) or len(blocks[path]) > GROUP_SIZE:
            raise ValueError(f'Invalid bundled profile: {path}, {style["id"]}')
        if not doc.get('Composition Library') and not design.get('Layout'):
            raise ValueError(f'Missing layout for {style["id"]}')
        if 'Composition Library' in doc and doc['Composition Library']['Style Name'] != design['Name']:
            raise ValueError(f'Wrong composition library in {path}')
        for asset in design.get('Reference Basis', {}).get('Approved Image Inputs', []):
            if asset not in files:
                raise ValueError(f'Missing image for {style["id"]}: {asset}')
