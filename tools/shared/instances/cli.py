"""Command line for the pack's isolated test instances (test/server, test/client). Run from anywhere.

  python -m tools.shared.instances.cli guard client|server        exit 1 (and name the pid) if that instance is running
  python -m tools.shared.instances.cli sync-server                locked server mods + own jars -> test/server/mods, then overrides
  python -m tools.shared.instances.cli sync-overrides             pack/overrides -> test/server (fast; used by the EMC loop)
  python -m tools.shared.instances.cli sync-client                mods + overrides -> test/client/mc (refuses while the client runs)
  python -m tools.shared.instances.cli run-server LOG CMDFILE     run the server with scripted console commands, log to test/server/LOG.log
Never launches or closes the client: that is always the user's call.
"""

import json
import sys
from pathlib import Path

from tools.core.constants.paths import OVERRIDES, ROOT
from tools.shared.instances.instance import (
    AmbiguousJarError,
    InstanceLayout,
    InstanceRunningError,
    MissingJarError,
    ServerRunner,
    TestInstance,
    parse_commands,
)


def pack_layout() -> 'InstanceLayout':
    """Where this pack's instances and jars are."""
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


def main(argv: list[str]) -> int:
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
