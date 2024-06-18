from collections import defaultdict
from typing import ContextManager, List

from rich.progress import Progress


class ResourceMessageHandler:
    def __init__(self, context_managers: List[ContextManager]):
        self.context_managers = context_managers
        self.pulsing_tasks = defaultdict(list)

    def print(self, message: str):
        for manager in self.context_managers:
            if isinstance(manager, Progress):
                manager.console.print(message)

    def add_pulsing_tasks(self, message: str, style: str | None = None):
        formated_message = self.message(message, style)
        for manager in (cm for cm in self.context_managers if isinstance(cm, Progress)):
            task_id = manager.add_task(formated_message, total=None)
            self.pulsing_tasks[manager].append(task_id)

    def complete_pulsing_tasks(self):
        completed = 100.0
        for manager, tasks in self.pulsing_tasks.items():
            for task_id in tasks:
                manager.update(task_id, completed=completed)

    @staticmethod
    def message(message: str, style: str | None = None):
        formated_message = f"[{style}]{message}[/{style}]" if style else message
        return formated_message
