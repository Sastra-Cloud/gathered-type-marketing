"""Build a Source variant with selectable Khmer fonts, leaving Source installed."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import tarfile
import zipfile

ROOT = Path(__file__).resolve().parent.parent
BACKUP = Path(os.environ["SOURCE_THEME_ARCHIVE"]).expanduser()
DEST = ROOT / 'outputs/gathered-type-source'
DEST.mkdir(parents=True, exist_ok=True)
with tarfile.open(BACKUP) as archive:
    archive.extractall(DEST, filter='data')
package = json.loads((DEST / 'package.json').read_text())
assert package['name'] == 'source' and package['version'] == '1.7.6'
package['name'] = 'gathered-type-source'
package['version'] = '1.7.6-gathered-type.1'
package['description'] = 'Ghost Source with Gathered Type Khmer typography from Google Fonts'
settings = package['config']['custom']
settings['title_font']['options'] += ['Bayon', 'Kantumruy Pro']
settings['title_font']['default'] = 'Bayon'
settings['body_font']['options'] += ['Content', 'Battambang']
settings['body_font']['default'] = 'Content'
assert len(settings) <= 20
(DEST / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
default = (DEST / 'default.hbs').read_text()
needle = '\n    {{ghost_head}}\n'
assert default.count(needle) == 1
default = default.replace(needle, '\n    {{ghost_head}}\n    {{> "gathered-type-typography"}}\n')
(DEST / 'default.hbs').write_text(default)
shutil.copy(ROOT / 'typography/gathered-type-typography.hbs', DEST / 'partials/gathered-type-typography.hbs')
shutil.copytree(ROOT / 'typography/assets', DEST / 'assets/fonts/khmer', dirs_exist_ok=True)
zip_path = ROOT / 'outputs/gathered-type-source.zip'
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as archive:
    for path in DEST.rglob('*'):
        if path.is_file(): archive.write(path, path.relative_to(DEST))
print('Built', zip_path, 'from Source 1.7.6; original backup SHA256', hashlib.sha256(BACKUP.read_bytes()).hexdigest())
