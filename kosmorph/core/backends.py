import shutil
import subprocess
import sys
from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True, slots=True)
class BackendStatus:
    name: str
    available: bool
    path: str | None = None
    version: str | None = None


@lru_cache(maxsize=1)
def detect_backends() -> dict[str, BackendStatus]:
    return {
        "libreoffice": _probe_cli("libreoffice", ["soffice", "libreoffice"], ["--version"]),
        "tesseract": _probe_cli("tesseract", ["tesseract"], ["--version"]),
        "7zip": _probe_cli("7zip", ["7z", "7za"], []),
        "ms_office": _probe_ms_office(),
    }


def _probe_cli(name: str, binaries: list[str], version_args: list[str]) -> BackendStatus:
    for binary in binaries:
        exe = shutil.which(binary)
        if exe:
            return BackendStatus(name=name, available=True, path=exe, version=_probe_version(exe, version_args))
    return BackendStatus(name=name, available=False)


def _probe_version(exe: str, version_args: list[str]) -> str | None:
    """Best effort: a backend stays usable even when it refuses to print a version."""
    if not version_args:
        return None
    try:
        proc = subprocess.run([exe, *version_args], check=False, capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return None
    lines = (proc.stdout or proc.stderr).splitlines()
    return lines[0].strip() if lines else None


def _probe_ms_office() -> BackendStatus:
    if sys.platform != "win32":
        return BackendStatus(name="ms_office", available=False)
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, r"Word.Application\CurVer") as key:
            ver, _ = winreg.QueryValueEx(key, "")
            return BackendStatus(name="ms_office", available=True, version=str(ver))
    except OSError:
        return BackendStatus(name="ms_office", available=False)
