"""Build the Source variant with Khmer fonts and native-card landing templates."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

ROOT=Path(__file__).resolve().parent.parent
subprocess.run([sys.executable,str(ROOT/'typography/build-theme.py')],cwd=ROOT,check=True)
DEST=ROOT/'outputs/gathered-type-source'
THEME = ROOT/'page-studio/theme'
default_template = DEST/'default.hbs'
default_template.write_text(default_template.read_text().replace(
    '<html lang="{{@site.locale}}">', '<html lang="{{@site.locale}}" dir=\'{{t "ltr"}}\'>'))
for source in THEME.rglob('*'):
    if not source.is_file():
        continue
    relative = source.relative_to(THEME)
    if relative.parts[0] == 'locales':
        target = DEST/relative
        target.parent.mkdir(parents=True, exist_ok=True)
        upstream = json.loads(target.read_text()) if target.exists() else {}
        pack = json.loads(source.read_text())
        if pack.get('ltr') not in ('ltr', 'rtl'):
            raise ValueError(f'{source}: translate "ltr" to "ltr" or "rtl"')
        target.write_text(json.dumps({**upstream, **pack}, ensure_ascii=False, indent=2)+'\n')
    elif source.suffix == '.hbs':
        target = DEST/relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    else:
        shutil.copy(source, DEST/('assets' if source.suffix in ('.css','.js') else '')/relative)
shutil.copy(ROOT/'page-studio/gathered-type-logo.hbs', DEST/'partials/gathered-type-logo.hbs')
shutil.copytree(ROOT/'page-studio/assets', DEST/'assets/brand', dirs_exist_ok=True)
package=json.loads((DEST/'package.json').read_text())
package['version']='1.7.6-gathered-type.19'
package['description']='Gathered Type Khmer typography and visually editable landing-page templates'
# home.hbs replaces Source's homepage, the only user of these two settings.
for unused in ('header_text','background_image'):
    package['config']['custom'].pop(unused, None)
settings = package['config']['custom']
settings.update({
    'alternate_brand': {'type': 'boolean', 'default': True, 'group': 'site-wide'},
    'brand_home_url': {'type': 'text', 'default': '', 'group': 'site-wide'},
    'brand_shop_url': {'type': 'text', 'default': '', 'group': 'site-wide'},
})
assert len(settings) <= 20
(DEST/'package.json').write_text(json.dumps(package,indent=2)+'\n')
with zipfile.ZipFile(ROOT/'outputs/gathered-type-source.zip','w',zipfile.ZIP_DEFLATED) as archive:
    for path in DEST.rglob('*'):
        if path.is_file():archive.write(path,path.relative_to(DEST))
print('Built Gathered Type Source with editable Book, Campaign, Resource, Event and Contest layouts.')
