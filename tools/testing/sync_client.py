"""Installs the locked mods, the pack's own jars and the overrides into test/client/mc. NEVER run while the test client is open."""
import glob, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from own_mods import own_jars

mc = 'test/client/mc'
os.makedirs(mc + '/mods', exist_ok=True)
for f in glob.glob(mc + '/mods/*.jar'):
    os.remove(f)
for r in json.load(open('pack/mods.lock.json')):
    shutil.copy(f"cache/jars/{r['fileID']}-{r['file']}", mc + '/mods/' + r['file'])
shutil.copytree('pack/overrides', mc, dirs_exist_ok=True)
for jar in own_jars():
    shutil.copy(jar, mc + '/mods/' + os.path.basename(jar))
print('client mods', len(glob.glob(mc + '/mods/*.jar')))
