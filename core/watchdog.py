import yaml
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class ConfigHandler(FileSystemEventHandler):
    def __init__(self, assistant):
        self.assistant = assistant

    def on_modified(self, event):
        if "permissions.yaml" in event.src_path:
            self.assistant.reload_permissions()

def start_watchdog(assistant):
    observer = Observer()
    observer.schedule(
        ConfigHandler(assistant),
        path="configs/",
        recursive=False
    )
    observer.start()