"""Command line for the pack's isolated test instances (test/server, test/client). Run from anywhere.

  python tools/testing/instance.py guard client|server        exit 1 (and name the pid) if that instance is running
  python tools/testing/instance.py sync-server                locked server mods + own jars -> test/server/mods, then overrides
  python tools/testing/instance.py sync-overrides             pack/overrides -> test/server (fast; used by the EMC loop)
  python tools/testing/instance.py sync-client                mods + overrides -> test/client/mc (refuses while the client runs)
  python tools/testing/instance.py run-server LOG CMDFILE     run the server with scripted console commands, log to test/server/LOG.log
Never launches or closes the client: that is always the user's call.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.instance import (
    AmbiguousJarError,
    InstanceLayout,
    InstanceRunningError,
    MissingJarError,
    ServerRunner,
    TestInstance,
    parse_commands,
)
from repo import OVERRIDES, ROOT


def pack_layout():
    config = json.loads((ROOT / 'packwright.json').read_text(encoding='utf-8'))
    return InstanceLayout(
        root=ROOT,
        lock_file=ROOT / config['lockFile'],
        jar_cache=ROOT / config['cache'] / 'jars',
        overrides=OVERRIDES,
        server_dir=ROOT / 'test' / 'server',
        client_dir=ROOT / 'test' / 'client',
        client_game_dir=ROOT / 'test' / 'client' / 'mc',
        own_jar_patterns=tuple(config.get('ownMods', [])),
        loader_version=config['loaderVersion'],
    )


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    layout = pack_layout()
    server = TestInstance(layout, layout.server_dir, 'server')
    client = TestInstance(layout, layout.client_dir, 'client')
    command, args = argv[0], argv[1:]
    try:
        if command == 'guard' and args and args[0] in ('client', 'server'):
            (client if args[0] == 'client' else server).ensure_stopped()
            print(args[0], 'is not running')
        elif command == 'sync-server':
            print('server mods', server.install_mods())
            server.install_overrides()
        elif command == 'sync-overrides':
            server.install_overrides()
        elif command == 'sync-client':
            print('client mods', client.install_mods())
            client.install_overrides()
        elif command == 'run-server' and len(args) == 2:
            commands = parse_commands(Path(args[1]).read_text(encoding='utf-8'))
            return ServerRunner.for_neoforge(server, layout.loader_version).run(
                commands, layout.server_dir / (args[0] + '.log')
            )
        else:
            print(__doc__)
            return 2
    except (InstanceRunningError, MissingJarError, AmbiguousJarError, ValueError) as error:
        print('refused:', error)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
