from django.db import models

from runs.models import Run


class AppError(Exception):
    pass


class AbortError(AppError):
    pass


class Operations(models.TextChoices):
    COPY = "copy", "Copy"
    UPDATE = "update", "Update"


class Genesis:

    def __init__(self, operation: Operations):
        self.operation = operation
        self.is_running = False
        self.run: Run | None = None
        self.copy_config = None
        self.update_config = None
        self.steps = []

    def start_run(self):
        self.is_running = True
        self.run = Run.objects.create()
        self.log_step({"step": "start", "log": ""})

    def log_step(self, log):
        pass

    def generate_copy_config(self):
        pass

    def run_copy(self):
        pass

    def generate_update_config(self):
        pass

    def run_update(self):
        pass

    def run_tasks(self):
        pass

    def end_run(self):
        self.is_running = False
        self.log_step({"step": "end", "log": ""})

    def main(self):
        try:
            self.start_run()
            match self.operation:
                case Operations.COPY:
                    self.generate_copy_config()
                    self.run_copy()
                case Operations.UPDATE:
                    self.generate_update_config()
                    self.run_update()
            self.run_tasks()
        except AbortError:
            self.log_step({"step": "abort", "log": "Operation aborted."})
        finally:
            self.end_run()
