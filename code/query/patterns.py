from ..core.graph import KnowledgeGraph

def find(graph: KnowledgeGraph, subject=None, predicate=None, object=None):
    if predicate is not None:
        rels = graph.by_predicate[predicate]
    else:
        rels = graph.relations

    resultados = []
    for r in rels:
        if subject is not None and r.source_name != subject:
            continue
        
        if object is not None and r.target_name != object:
            continue
        resultados.append(r)
        
    return resultados