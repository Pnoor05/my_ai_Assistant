"""Core functionality package"""
from .assistant import Assistant
from .exceptions import (
    AssistantError,
    SecurityViolationError,
    HardwareError
)
from .watchdog import start_watchdog

__all__ = [
    'Assistant',
    'AssistantError',
    'SecurityViolationError',
    'HardwareError',
    'start_watchdog'
]