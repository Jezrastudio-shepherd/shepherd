from common.scripts.bootstrap import setup_django
setup_django()

from django.utils import timezone
from runs.genesis import (

    AbortError,
    genesis_copy,
    TestingConfig
)
from runs.models import Run, RunLog, Operations, RunStatuses
# TODO TBE = TO Be Expanded upon


class Genesis:
    genesis_copy = genesis_copy
    def __init__(self, operation: Operations):
        self.operation = operation
        self.is_running = False
        self.run: Run | None = None
        self.copy_config = None
        self.update_config = None

    def start_run(self):
        self.is_running = True
        self.run = Run.objects.create()
        self.run.status = RunStatuses.STARTED
        if self.run:
            log = f"Successfully started run {self.run.uuid} @ {self.run.created_at}"
            self.log_step({"step": "start", "log": log})

    def log_step(self, log: dict):
        step = log["step"]
        log_text = log["log"]
        RunLog.objects.create(run=self.run, step=step, log=log_text)

    def generate_copy_config(self):
        print("Generating copy config")
        self.log_step({
            "step": "generate-copy-config",
            "log": "Generating copy config.",
        })
        self.copy_config = TestingConfig # todo replace with config generation logic

    def run_copy(self):
        print("Running copy")
        self.log_step({"step": "run-copy", "log": "Running genesis copy. TBE"})
        self.genesis_copy(copy_config=self.copy_config, run_instance=self.run)
        self.log_step({"step": "run-copy", "log": "Ending copy operation. TBE"})

    def generate_update_config(self):
        pass

    def run_update(self):
        pass

    def run_tasks(self):
        print("Running tasks")
        self.log_step({"step": "run-tasks", "log": "Running tasks. TBE"})

    def end_run(self):
        self.is_running = False
        if self.run:
            if self.run.status != RunStatuses.ABORTED:
                self.run.status = RunStatuses.FINISHED
            self.run.save()
            log = f"Successfully exited run {self.run.uuid} @ {timezone.now()} with status {self.run.status}"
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
            self.run.status = RunStatuses.ABORTED
        finally:
            self.end_run()


if __name__ == "__main__":
    app = Genesis(operation=Operations.COPY)
    app.main()
