from pathlib import Path
import re
text = Path('src/data/modulesData.ts').read_text(encoding='utf-8')
modules = re.split(r'\n  \{\n    slug: "', text)[1:]
for m in modules:
    slug = m.split('"', 1)[0]
    ex = re.search(r'exercises: \[(.*?)\]\n\s*\}', m, re.S)
    if ex:
        items = re.findall(r'\{\s*question:', ex.group(1))
        print(slug, len(items))
    else:
        print(slug, 'no exercises')
