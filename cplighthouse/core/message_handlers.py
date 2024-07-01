from typing import ContextManager, List

from rich.progress import Progress


class ResourceMessageHandler:
    def __init__(self, context_managers: List[ContextManager]):
        self.context_managers = context_managers

    def print(self, message: str, style: str | None = None):
        formatted_message = self.message(message, style)
        for manager in self.context_managers:
            if isinstance(manager, Progress):
                manager.console.print(formatted_message)

    def progress_managers(self):
        for manager in self.context_managers:
            if isinstance(manager, Progress):
                yield manager

    def add_pulsing_tasks(self, message: str, style: str | None = None):
        status = 0.0
        formated_message = self.message(message, style)
        pulsing_tasks = []
        for manager in self.progress_managers():
            task_id = manager.add_task(formated_message, total=None)
            pulsing_tasks.append([manager, task_id, status])
        return pulsing_tasks

    @staticmethod
    def increment_tasks(tasks):
        for task in tasks:
            manager, task_id, status = task
            status += 1.0
            task[-1] = status
            manager.update(task_id, advance=status)

    @staticmethod
    def complete_pulsing_tasks(pulsing_tasks):
        completed = 100.0
        for manager, task_id, _ in pulsing_tasks:
            manager.update(task_id, completed=completed)

    @staticmethod
    def message(message: str, style: str | None = None):
        formated_message = f"[{style}]{message}[/{style}]" if style else message
        return formated_message
