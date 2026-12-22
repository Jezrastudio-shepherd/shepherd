from django.db import models
from django.utils import timezone
from common.scripts.bootstrap import setup_django
setup_django()
from runs.models import Run, RunLog


class AppError(Exception):
    pass


class AbortError(AppError):
    pass

class TaskError(AppError):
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

    def start_run(self):
        self.is_running = True
        self.run = Run.objects.create()
        if self.run:
            log = f"Successfully started run {self.run.uuid} @ {self.run.created_at}"
            self.log_step({"step": "start", "log": log})

    def log_step(self, log: dict):
        step = log["step"]
        log_text = log["log"]
        RunLog.objects.create(run=self.run, step=step, log=log_text)

    def generate_copy_config(self):
        print("Generating copy config")

    def run_copy(self):
        print("Running copy")

    def generate_update_config(self):
        pass

    def run_update(self):
        pass

    def run_tasks(self):
        print("Running tasks")

    def end_run(self):
        self.is_running = False
        now = timezone.now()
        if self.run:
            log = f"Successfully ended run {self.run.uuid} @ {now}"
            self.log_step({"step": "end", "log": log})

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

if __name__ == "__main__":
    app = Genesis(operation=Operations.COPY)
    app.main()