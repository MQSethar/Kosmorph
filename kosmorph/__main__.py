import sys

import kosmorph.modules  # noqa: F401
from kosmorph.cli.commands import run_cli
from kosmorph.core.plugins import load_external_plugins


def main() -> None:
    load_external_plugins()
    sys.exit(run_cli())


if __name__ == "__main__":
    main()
