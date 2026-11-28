from .backends import BackendStatus, detect_backends
from .config import ConfigManager
from .contracts import ConflictPolicy, MoveOperation, TaskContext, TaskResult
from .paths import app_config_dir, app_data_dir, ensure_dir, plugins_dir
from .registry import ActionSpec, register_action, registry
from .runner import JobHandle, TaskRunner
from .safety import UndoJournal, atomic_output, resolve_destination

__all__ = [
    "ActionSpec",
    "BackendStatus",
    "ConfigManager",
    "ConflictPolicy",
    "JobHandle",
    "MoveOperation",
    "TaskContext",
    "TaskResult",
    "TaskRunner",
    "UndoJournal",
    "app_config_dir",
    "app_data_dir",
    "atomic_output",
    "detect_backends",
    "ensure_dir",
    "plugins_dir",
    "register_action",
    "registry",
    "resolve_destination",
]
