"""mockup → hermes.engine backward-compatibility shim.

All DOM engine code moved to hermes/engine/. This module re-exports
everything from there so existing OpenCode imports still work.
"""
from hermes.engine import *  # noqa: F401, F403
