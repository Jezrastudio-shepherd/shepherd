from typing import TYPE_CHECKING
import re

if TYPE_CHECKING:
    from apps.runs.models import Run


def log_executed_file_actions(run: Run, captured_output: str):
    pattern = r"^[ \t]*(identical|create|conflict|force|overwrite|skip)[ \t]+(.+)$"
    compiled_file_actions = re.findall(pattern, captured_output, re.MULTILINE)
    file_actions = ""
    for status, file in compiled_file_actions:
        file_actions += f"{status}: {file}\n"
    run.completed_file_actions = file_actions
    return file_actions


def serializable_answers(answers_map):
    """
    Serializes the copier answers map into a python dict.
    """
    combined = answers_map.combined
    return {
        key: value
        for key, value in combined.items()
        if not key.startswith("_") and not callable(value)
    }
