class KnowledgeGraphException(Exception):
    pass

class EntityNotFound(KnowledgeGraphException):
    def __init__(self, entity_name: str):
        super().__init__(f"Entity not found: {entity_name}")
        self.entity_name = entity_name