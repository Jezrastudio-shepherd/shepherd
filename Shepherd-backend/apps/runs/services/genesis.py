from contextlib import redirect_stderr
from rich.text import Text
lazy import copier
lazy import io
lazy from copier.errors import TaskError, CopierError
lazy import re
from runs.utils import serializable_answers
from pydantic import BaseModel
from  pathlib import Path

class GenesisCopyConfigBaseModel(BaseModel):
    defaults: bool
    overwrite: bool
    pretend: bool
    quiet: bool
    unsafe: bool
    vcs_ref: str


class GenesisCopyConfigModel(GenesisCopyConfigBaseModel):
    copier_data_dict: dict
    destination_path: str | Path
    source_path: str

def genesis_copy(config: GenesisCopyConfigModel):
    """
    This function takes in a configuration object, it will then map the config data to the corresponding copier variables.
    Once mapped, it will attempt to run copier copy and if successful, it will return the user's answers as a dictionary.
    """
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
        except CopierError as copier_error:
            return {
                "status": "error",
                "message": f"Copier execution failed: {copier_error}",
            }
        except TaskError as task_error:
            return {
                "status": "error",
                "message": f"Task execution failed: {task_error}",
            }

    raw_output_text = captured_output.getvalue()
    output_text = Text.from_ansi(raw_output_text).plain

    compiled_actions = compile_file_actions(output_text)
    if compiled_actions:
        save_actions_for_run(compiled_actions)
    return {"status": "success", "answers": answers}

def compile_file_actions(captured_output):
    pattern = r"^[ \t]*(identical|create|conflict|force|overwrite|skip)[ \t]+(.+)$"
    results = re.findall(pattern, captured_output, re.MULTILINE)
    return results

def save_actions_for_run(compiled_file_actions):
    for status, file in compiled_file_actions:
        f"{status}: {file}\n"
