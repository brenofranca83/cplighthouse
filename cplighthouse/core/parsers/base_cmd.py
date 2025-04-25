import os
import stat
import subprocess
from pathlib import Path


class ReadAndExecutionPermission:
    def __init__(self, file: Path):
        self._file_path = file
        self._initial_permission = self.get_file_permission()

    def get_file_permission(self):
        try:
            permission = os.stat(self._file_path)
        except FileNotFoundError as exc:
            raise FileNotFoundError(f"File {self._file_path} does not exist.") from exc
        return permission.st_mode

    def give_execution_permission(self):
        os.chmod(
            self._file_path, stat.S_IRUSR | stat.S_IXUSR | stat.S_IXGRP | stat.S_IRGRP
        )

    def restore_initial_permission(self):
        os.chmod(self._file_path, self._initial_permission)

    def __enter__(self):
        self.give_execution_permission()

    def __exit__(self, *args):
        self.restore_initial_permission()


def run_sub_process(command, env=None, shell=False):
    try:
        completed_process = subprocess.run(
            command, capture_output=True, text=True, check=True, shell=shell, env=env
        )
        return completed_process.stdout + completed_process.stderr

    except subprocess.CalledProcessError as exc:
        raise exc
