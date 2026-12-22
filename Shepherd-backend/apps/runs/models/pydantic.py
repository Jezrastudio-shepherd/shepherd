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