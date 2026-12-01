from collections import defaultdict
from .entity import Entity
from .relation import Relation
from ..exceptions import EntityNotFound

class KnowledgeGraph:
    #construtor feio da murrinha de python, o de java eh mais bonito
    def __init__(self):
        self.entities = {}
        self.relations = []
        self.outgoing = defaultdict(list)
        self.incoming = defaultdict(list)
        self.by_predicate = defaultdict(list)

    
    #mesma coisa do prox comentario antes de um método, eu fiz os comentários de baixo pra cima lol >w<
    def add_entity(self, entity):
        self.entities[entity.name] = entity

    def get_entity(self, name):
        if name not in self.entities:
            raise EntityNotFound(name)
        return self.entities[name]

    #automatizar quando for fazer a base enorme da murrinha
    def add_relation(self, relation):
        self.get_entity(relation.source_name)
        self.get_entity(relation.target_name)

        self.relations.append(relation)
        self.outgoing[relation.source_name].append(relation)
        self.incoming[relation.target_name].append(relation)
        self.by_predicate[relation.predicate].append(relation)

    def remove_entity(self, entity_name):
        if entity_name not in self.entities:
            return
        
        for rel in list(self.outgoing.get(entity_name, [])):
            self.remove_relation(rel)

        for rel in list(self.incoming.get(entity_name, [])):
            self.remove_relation(rel)
        
        del self.entities[entity_name]
        if entity_name in self.outgoing: del self.outgoing[entity_name]
        if entity_name in self.incoming: del self.incoming[entity_name]

    #se ele estão juntinho 
    def next_to_eachother(self, name, predicate=None):
        rels = self.outgoing.get(name, [])
        if predicate:
            return [relation.target_name for relation in rels if relation.predicate == predicate]
        return [relation.target_name for relation in rels]

    def relations_list(self):
        return list(self.relations)

    def remove_relation(self, relation):
        if relation in self.relations:
            self.relations.remove(relation)
            self.outgoing[relation.source_name].remove(relation)
            self.incoming[relation.target_name].remove(relation)
            self.by_predicate[relation.predicate].remove(relation)
    
        