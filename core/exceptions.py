class AssistantError(Exception):
    """Base exception with logging"""
    def __init__(self, message, severity="ERROR"):
        self.severity = severity
        super().__init__(message)
        self.log_error(message)

    def log_error(self, message):
        with open("logs/errors.log", "a") as f:
            f.write(f"[{self.severity}] {message}\n")

class SecurityViolationError(AssistantError):
    """For permission failures"""
    def __init__(self, action, user):
        super().__init__(
            f"Security violation: {user} attempted {action}",
            severity="CRITICAL"
        )

class HardwareError(AssistantError):
    """Acceleration failures"""
    pass