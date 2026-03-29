"""AI Employee Watchers package."""

__version__ = "0.1.0"

from .base_watcher import BaseWatcher
from .filesystem_watcher import FileSystemWatcher

__all__ = ["BaseWatcher", "FileSystemWatcher"]
