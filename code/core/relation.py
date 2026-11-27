from dataclasses import dataclass, field
from typing import Any

@dataclass
class Relation:
    #atributos das relações comuns yipee
    source_name:str
    predicate:str
    target_name:str
    properties: dict[str, Any] = field(default_factory=dict)

