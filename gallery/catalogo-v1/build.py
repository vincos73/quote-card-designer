"""Build the public V1 catalog from its versioned sources and approved previews."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil

import yaml

ROOT = Path(__file__).resolve().parent
DEFAULT_OUT = ROOT.parents[1] / 'build/catalogo-v1-dist'


def build(output: Path) -> None:
    src = ROOT / 'src'
    data = json.loads((src / 'style-data.json').read_text())
    catalog = yaml.safe_load((ROOT.parents[1] / 'references/catalogo-v1.yaml').read_text())
    by_id = {style['id']: style for style in catalog['styles']}
    manifest = json.loads((ROOT / 'asset-manifest.json').read_text())
    expected = {asset['style_id']: asset for asset in manifest['assets']}
    ids = [style['id'] for style in data['items']]
    families = {family['id'] for family in data['families']}
    if len(ids) != len(set(ids)) or set(ids) != set(expected):
        raise ValueError('Catalog and image manifest do not match')
    if set(ids) != set(by_id) or len(ids) != len(catalog['styles']):
        raise ValueError('Visual catalog and distributed style selection do not match')
    if data['version'] != catalog['catalog_version'] or data['version'] != manifest['v1_catalog_version']:
        raise ValueError('Visual catalog, image manifest and skill versions differ')
    if any(style['family'] not in families for style in data['items']):
        raise ValueError('Unknown category')
    output.mkdir(parents=True, exist_ok=True)
    (output / 'assets').mkdir(exist_ok=True)
    for style in data['items']:
        entry = by_id[style['id']]
        long_text = entry.get('long_text', False)
        if not isinstance(long_text, bool) or style.get('long_text', False) is not long_text:
            raise ValueError(f"Long text filter differs from the skill catalog: {style['id']}")
        style['aliases'] = entry['aliases']
        style['tags'] = entry['tags']
        relative = Path(style['asset'])
        if relative.is_absolute() or '..' in relative.parts or relative.parts[0] != 'assets':
            raise ValueError('Invalid asset path')
        source = ROOT / relative
        if hashlib.sha256(source.read_bytes()).hexdigest() != expected[style['id']]['asset_sha256']:
            raise ValueError(f"Image checksum mismatch: {style['id']}")
        shutil.copy2(source, output / relative)
    encoded = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    page = (src / 'index.html').read_text().replace('__CATALOG_VERSION__', data['version']).replace('__STYLE_COUNT__', str(len(ids))).replace('__STYLE_DATA__', encoded)
    (output / 'index.html').write_text(page)
    for name in ('catalog.css', 'catalog.js'):
        shutil.copy2(src / name, output / 'assets' / name)
    if (src / 'assets').is_dir():
        shutil.copytree(src / 'assets', output / 'assets', dirs_exist_ok=True)
    # A reused output directory can still contain previews from earlier releases.
    # Only remove exact copies of archived images, never unrelated local files.
    active = {item['asset'] for item in data['items']}
    for archived in (ROOT / 'archivio').glob('*/*.jpg'):
        relative = f'assets/{archived.name}'
        stale = output / relative
        if relative in active or not stale.is_file():
            continue
        if stale.read_bytes() != archived.read_bytes():
            raise ValueError(f'Unexpected local preview at {stale}. Use a fresh output directory.')
        stale.unlink()
    print(f'{output}: {len(ids)} stili, {len(families)} categorie')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=DEFAULT_OUT)
    build(parser.parse_args().output)
