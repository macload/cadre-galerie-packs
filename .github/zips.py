"""Un zip par pack (images et miniatures), toujours identique d'une machine à l'autre : le catalogue peut en donner l'empreinte.
  python3 .github/zips.py catalogue        note adresse, taille et empreinte de chaque zip dans catalog.json (à lancer avant d'envoyer)
  python3 .github/zips.py fabriquer DOSSIER   écrit les zips (fait par GitHub, voir workflows/zips.yml)
"""
import hashlib, io, json, os, sys, zipfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://github.com/macload/framewall-packs/releases/download/packs/'

def make(pack):
    files = sorted({f for o in json.load(open(os.path.join(R, pack['index']))) for f in (o['file'], o['thumb'])})
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_STORED) as z:   # des JPEG : les compresser ne gagne rien
        for f in files:
            i = zipfile.ZipInfo(f, (2026, 1, 1, 0, 0, 0)); i.create_system = 3; i.external_attr = 0o644 << 16
            z.writestr(i, open(os.path.join(R, f), 'rb').read())
    return out.getvalue()

p = os.path.join(R, 'catalog.json'); cat = json.load(open(p))
for k in cat['packs']:
    b = make(k); name = '%s-%d.zip' % (k['id'], k['version'])
    if sys.argv[1] == 'catalogue':
        k.update(zip=URL + name, zipBytes=len(b), zipSha=hashlib.sha256(b).hexdigest())
    else:
        assert k.get('zipSha') == hashlib.sha256(b).hexdigest(), name + " : lancer d'abord « zips.py catalogue »"
        open(os.path.join(sys.argv[2], name), 'wb').write(b)
    print(name, len(b))
if sys.argv[1] == 'catalogue':
    cat['base'] = 'https://raw.githubusercontent.com/macload/framewall-packs/main/'
    json.dump(cat, open(p, 'w'), ensure_ascii=False, indent=1)
