from typing import ContextManager, List

from rich.progress import Progress


class ResourceMessageHandler:
    def __init__(self, context_managers: List[ContextManager]):
        self.context_managers = context_managers

    def print(self, message: str):
        for manager in self.context_managers:
            if isinstance(manager, Progress):
                manager.console.print(message)
