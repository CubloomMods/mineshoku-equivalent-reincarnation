import glob
import re
import sys
import zipfile


def main() -> None:
    """Prints the recipes in a jar that make the named items."""
    target = sys.argv[1]
    for j in glob.glob('test/server/mods/*.jar'):
        z = zipfile.ZipFile(j)
        for n in z.namelist():
            if re.match(r'data/[^/]+/recipe/.*\.json$', n):
                t = z.read(n).decode('utf-8', 'ignore')
                m = re.search(r'"(result|results|output|outputs)"\s*:.*?' + re.escape(target), t, re.S)
                if m and target in t:
                    print(j.split('/')[-1][:24], n)


if __name__ == '__main__':
    main()
