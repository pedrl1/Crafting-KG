import subprocess

def to_dot(graph, path="grafo.dot"):
    linhas = ["digraph KnowledgeGraph {", "    rankdir=LR;", '    node [shape=box, style=rounded];']
    
    for ent in graph.entities.values():
        linhas.append(f'    "{ent.name}" [label="{ent.name}"];')
    
    for rel in graph.relations:
        label = rel.predicate
        if rel.properties:
            props = "\\n".join([f"{k}:{v}" for k, v in rel.properties.items()])
            label = f"{rel.predicate}\\n({props})"
        linhas.append(f'    "{rel.source_name}" -> "{rel.target_name}" [label="{label}"];')
    
    linhas.append("}")
    
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))
    
    try:
        subprocess.run(["dot", "-Tsvg", path, "-o", path.replace(".dot", ".svg")], check=True)
        print(f"Imagem gerada: {path.replace('.dot', '.svg')}")
    except FileNotFoundError:
        print("Instale o graphviz: sudo pacman -S graphviz")