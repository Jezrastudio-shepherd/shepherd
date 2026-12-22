import copier, io
from rich.text import Text
from contextlib import redirect_stderr
from copier.errors import CopierError
from runs.genesis.utils import (
    serializable_answers,
)
from runs.genesis.exceptions import AppError
from runs.genesis.utils import log_executed_file_actions


def genesis_copy(self, copy_config, run_instance):
    config = copy_config
    captured_output = io.StringIO()
    with redirect_stderr(captured_output):
        try:
            worker = copier.run_copy(
                dst_path=config.destination_path,
                src_path=config.source_path,
                overwrite=config.overwrite,
                unsafe=config.unsafe,
                pretend=config.pretend,
                data=config.copier_data_dict,
                defaults=config.defaults,
                quiet=config.quiet,
                vcs_ref=config.vcs_ref,
            )
            answers = serializable_answers(worker.answers)
            self.log_step({"step": "run-copy", "log": f"Captured answers {answers}"})
            self.run.submitted_answers = answers
        except CopierError as copier_error:
            self.log_step({"step": "run-copy", "log": f"Exception: {copier_error}"})
            raise AppError(copier_error)

    raw_output_text = captured_output.getvalue()
    output_text = Text.from_ansi(raw_output_text).plain

    executed_actions = log_executed_file_actions(captured_output=output_text, run=run_instance)
    self.log_step({"step": "run-copy", "log": f"Logged executed file actions: {executed_actions}"})
