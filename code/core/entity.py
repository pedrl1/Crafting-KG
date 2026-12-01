from dataclasses import dataclass, field
from typing import Any

@dataclass
class Entity:
    #atributos :3
    name:str
    category:str
    properties: dict[str, Any] = field(default_factory=dict)

    def __hash__ (self) -> int:
        return hash(self.name)

    #python as vezes buga quando vai igualar dois objetos iguais então esse método vai permitir a comparação :3
    def __eq__ (self, other: object) -> bool:
        return isinstance (other, Entity) and self.name == other.name
    