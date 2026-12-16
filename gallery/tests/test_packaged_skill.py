"""Check the actual release selection after extracting a fresh archive."""
from pathlib import Path
import posixpath
import re
import sys
import tempfile
import unittest
from urllib.parse import quote, unquote, urlsplit
import zipfile

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from package_resources import INLINE_NOTE
from package_skill import ROOT, package
from skill_archive import STYLE_CARDS, dump, validate
from style_resources import load_style_document


class PackagedSkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        output = Path(cls.temp.name).resolve()
        archive = package(output / 'candidate.zip')
        with zipfile.ZipFile(archive) as source:
            if source.testzip() is not None:
                raise AssertionError('Corrupt archive')
            cls.entries = source.namelist()
            cls.executable = [i.filename for i in source.infolist() if (i.external_attr >> 16) & 0o111]
            cls.files = {name.removeprefix('quote-card-designer/'): source.read(name)
                         for name in cls.entries}
            source.extractall(output / 'extracted')
        cls.extracted = output / 'extracted/quote-card-designer'
        cls.catalog = yaml.safe_load((ROOT / 'references/catalogo-v1.yaml').read_text())
        cls.policy = yaml.safe_load((ROOT / 'gallery/package-resources.yaml').read_text())
        cls.index = yaml.safe_load(cls.files['references/catalogo-v1.yaml'])
        cls.styles = {s['id']: s for s in cls.index['styles']}
        cls.blocks = {name: yaml.safe_load(cls.files[name])
                      for name in {s['profile'] for s in cls.index['styles']}}

    def test_single_skill_folder_and_metadata(self):
        self.assertLessEqual(len(self.entries), 100)
        self.assertEqual(self.executable, [])
        self.assertEqual(len(self.entries), len(set(self.entries)))
        for name in self.entries:
            self.assertTrue(name.startswith('quote-card-designer/'), name)
            self.assertFalse(any(part.startswith('.') for part in Path(name).parts), name)
        meta = yaml.safe_load(self.files['SKILL.md'].decode().split('---', 2)[1])
        source = yaml.safe_load((ROOT / 'SKILL.md').read_text().split('---', 2)[1])
        self.assertEqual(meta['name'], 'quote-card-designer')
        self.assertEqual(meta['metadata']['version'], source['metadata']['version'])
        self.assertTrue(0 < len(meta['description'].strip()) <= 200)
        self.assertEqual(self.files['agents/openai.yaml'], (ROOT / 'agents/openai.yaml').read_bytes())

    def test_file_limit_includes_every_entry(self):
        files = dict(self.files)
        for i in range(100 - len(files)):
            files[f'references/extra-{i}.md'] = b'Extra guide'
        validate(files)
        with self.assertRaises(ValueError):
            validate({**files, 'references/one-too-many.md': b'Extra guide'})

    def test_gemini_folder_is_self_contained_and_has_no_scripts(self):
        self.assertTrue((self.extracted / 'SKILL.md').is_file())
        self.assertFalse((self.extracted / 'scripts').exists())
        self.assertTrue(all(Path(name).suffix in {'.md', '.yaml', '.png', '.jpg', '.jpeg'}
                            for name in self.files))
        for path, content in [('scripts/apply_logo.py', b'pass'), ('test.js', b''),
                              ('extra.zip', b''), ('example.md', b'```sh\ncommand\n```'),
                              ('guide.md', b'scripts/apply_logo.py')]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                validate({**self.files, path: content})

    def test_gemini_size_limits(self):
        with self.assertRaisesRegex(ValueError, 'size'):
            validate({**self.files, 'SKILL.md': self.files['SKILL.md'] + b' ' * 10_000_001})
        chunk = b' ' * 5_000_000
        with self.assertRaisesRegex(ValueError, 'size'):
            validate({**self.files, **{f'extra-{i}.md': chunk for i in range(20)}})

    def test_catalog_keeps_exact_selection_order_and_metadata(self):
        self.assertEqual(self.index['schema_version'], '2.0')
        for key in self.catalog.keys() - {'schema_version', 'styles'}:
            self.assertEqual(self.index[key], self.catalog[key])
        self.assertEqual(len(self.styles), len(self.index['styles']))
        self.assertEqual(list(self.styles), [s['id'] for s in self.catalog['styles']])
        for original in self.catalog['styles']:
            style = self.styles[original['id']]
            self.assertEqual(style, {**original, 'profile': style['profile']})
            self.assertRegex(style['profile'], rf"^references/{style['family']}-[0-9]{{2}}\.yaml$")
        for path, block in self.blocks.items():
            expected = [s['id'] for s in self.index['styles'] if s['profile'] == path]
            self.assertEqual(list(block), expected)
            self.assertLessEqual(len(block), 4)
        self.assertEqual({p for p in self.files if p.endswith(('.yaml', '.yml'))},
                         {*self.blocks, 'references/catalogo-v1.yaml', 'agents/openai.yaml'})

    def test_every_profile_and_composition_preserves_all_fields(self):
        # The only differences allowed are relocated resources and pinned study links.
        base = self.policy['archive_repository'] + '/blob/'
        archived = set(self.policy['archive_assets'])

        def relocated_profile(profile, directory):
            def relative(path):
                return path if path.startswith('references/') else posixpath.normpath(
                    posixpath.join(directory, path))

            def note(match):
                path = relative(match.group())
                self.assertTrue((ROOT / path).is_file(), path)
                return base + self.policy['study_revision'] + '/' + quote(path)

            def relocate(value):
                if isinstance(value, dict):
                    return {k: ([relative(p) for p in v] if k == 'Approved Image Inputs'
                                else relocate(v)) for k, v in value.items()}
                if isinstance(value, list):
                    return [relocate(item) for item in value]
                if isinstance(value, str) and not value.startswith(('https://', 'http://')):
                    path = relative(value)
                    if path in archived:
                        return base + self.policy['archive_revision'] + '/' + quote(path)
                    return INLINE_NOTE.sub(note, value)
                return value

            return relocate(profile)

        for style in self.catalog['styles']:
            with self.subTest(style=style['id']):
                original, companions = load_style_document(ROOT / style['profile'])
                if companions:
                    library = original.pop('Composition Library')
                expected = relocated_profile(original, posixpath.dirname(style['profile']))
                if companions:
                    directory = companions[0].relative_to(ROOT).parent.as_posix()
                    expected['Composition Library'] = relocated_profile(library, directory)
                location = self.styles[style['id']]['profile']
                actual = self.blocks[location][style['id']]
                self.assertEqual(actual, expected)

    def test_long_text_selection_matches_the_distributed_portion_of_the_library(self):
        library = yaml.safe_load((ROOT / 'references/catalogo-stili.yaml').read_text())
        expected = {s['id'] for s in library['styles']
                    if s.get('release_candidate') and s.get('long_text') is True}
        actual = {s['id'] for s in self.index['styles'] if s.get('long_text') is True}
        self.assertEqual(actual, expected)
        self.assertEqual(actual, {
            'editorial-matrix', 'filament-collage', 'grottesco-editoriale-doppia-lettura',
            'literary-editorial', 'marker-editorial', 'racconto-sul-margine',
        })

    def test_story_in_the_margin_preserves_the_original_name_and_alias(self):
        entry = self.styles['racconto-sul-margine']
        self.assertEqual(entry['name'], 'Story in the Margin')
        self.assertIn('racconto sul margine', entry['aliases'])
        profile = self.blocks[entry['profile']][entry['id']]
        self.assertEqual(profile['Design Style']['Name'], entry['name'])
        self.assertTrue(profile['Design Style']['Layout'])

    def test_missing_layout_without_compositions_blocks_packaging(self):
        entry = self.styles['racconto-sul-margine']
        path = entry['profile']
        block = yaml.safe_load(self.files[path])
        del block[entry['id']]['Design Style']['Layout']
        with self.assertRaisesRegex(ValueError, 'Missing layout for racconto-sul-margine'):
            validate({**self.files, path: dump(block)})

    def test_style_cards_ship_with_the_skill_and_match_the_source(self):
        self.assertEqual(self.files[STYLE_CARDS], (ROOT / STYLE_CARDS).read_bytes())
        rows = [line.split('|')[1].strip() for line in self.files[STYLE_CARDS].decode().splitlines()
                if line.startswith('| ')][2:]
        self.assertEqual(rows, list(self.styles))

    def test_broken_style_card_index_blocks_packaging(self):
        guide = self.files[STYLE_CARDS].decode().splitlines()
        for last in [[], [guide[-2]], [guide[-1].rsplit('|', 2)[0] + '| |']]:
            with self.subTest(last=last), self.assertRaisesRegex(ValueError, '(?i)style card'):
                validate({**self.files, STYLE_CARDS: '\n'.join(guide[:-1] + last).encode()})

    def test_paper_names_and_aliases_preserve_the_two_historical_link_targets(self):
        # A name with spaces must not be converted to an ID by inserting hyphens.
        names = {name.casefold(): entry['id'] for entry in self.styles.values()
                 for name in (entry['name'], *entry['aliases'])}
        for name, alias, key in [('Embossed Paper', 'carta in rilievo', 'embossed-paper-raised'),
                                 ('Debossed Paper', 'carta in incavo', 'embossed-paper')]:
            with self.subTest(name=name):
                self.assertEqual(names[name.casefold()], key)
                self.assertEqual(names[alias], key)
                style = self.styles[key]
                self.assertEqual(self.blocks[style['profile']][key]['Design Style']['Name'], name)

    def test_spec_sheet_aliases_load_the_three_development_compositions(self):
        entry = self.styles['spec-sheet']
        self.assertEqual(entry['family'], 'disegno-tecnico')
        self.assertTrue({'scheda tecnica editoriale', 'tavola di dettaglio'} <= set(entry['aliases']))
        profile = self.blocks[entry['profile']][entry['id']]
        self.assertEqual(profile['Design Style']['Name'], 'Spec Sheet')
        families = profile['Composition Library']['Families']
        self.assertEqual({f['id'] for f in families}, {
            'tavola-in-due-registri', 'fascia-di-rilievo', 'sequenza-e-variazione',
        })

    def test_blueprint_names_resolve_to_distinct_profiles(self):
        names = {}
        for style in self.index['styles']:
            for name in (style['id'], style['name'], *style['aliases']):
                names.setdefault(name.strip().casefold(), set()).add(style['id'])
        self.assertEqual(names['blueprint'], {'blueprint'})
        self.assertEqual(names['cianografia'], {'blueprint'})
        self.assertEqual(names['digital blueprint'], {'digital-blueprint'})
        self.assertEqual(names['blueprint digitale'], {'digital-blueprint'})

    def test_markdown_links_resolve_with_no_access_to_the_source_tree(self):
        for path in self.extracted.rglob('*.md'):
            for target in re.findall(r'\]\(([^\s)]+)\)', path.read_text()):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(file=str(path.relative_to(self.extracted)), link=target):
                    resource = (path.parent / unquote(url.path)).resolve()
                    self.assertTrue(resource.is_relative_to(self.extracted))
                    self.assertTrue(resource.is_file())

    def test_operational_assets_are_exact_and_archive_is_not_embedded(self):
        for name in self.policy['runtime_assets']:
            self.assertEqual((self.extracted / name).read_bytes(), (ROOT / name).read_bytes())
        for name in self.policy['archive_assets']:
            self.assertFalse((self.extracted / name).exists(), name)
        binary = {p.relative_to(self.extracted).as_posix() for p in self.extracted.rglob('*')
                  if p.is_file() and p.suffix not in {'.yaml', '.yml', '.md'}}
        self.assertEqual(binary, set(self.policy['runtime_assets']))


if __name__ == '__main__':
    unittest.main()
