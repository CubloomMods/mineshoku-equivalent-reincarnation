"""Installs the locked server-side mods plus the pack's own jars into test/server/mods (jars come from cache/jars: run `packwright fetch`)."""
import glob, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from own_mods import own_jars

d = 'test/server/mods'
os.makedirs(d, exist_ok=True)
for f in glob.glob(d + '/*.jar'):
    os.remove(f)
for r in json.load(open('pack/mods.lock.json')):
    if r['sides'] == ['Client']:
        continue
    shutil.copy(f"cache/jars/{r['fileID']}-{r['file']}", d + '/' + r['file'])
for jar in own_jars():
    shutil.copy(jar, d + '/' + os.path.basename(jar))
print('server mods', len(glob.glob(d + '/*.jar')))
