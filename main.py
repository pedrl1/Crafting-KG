from code.core.graph import KnowledgeGraph
from code.data.minecraft_data import load
from code.query.bfs import shortest_path
from code.query.patterns import find
from code.IO.dot import to_dot

def main():
    g = KnowledgeGraph()
    load(g)
    
    print(f"Nós: {len(g.entities)}, Arestas: {len(g.relations)}")

    print("\nCaminho para Diamond Pickaxe:")
    caminho = shortest_path(g, "oak_log", "diamond_pickaxe")
    print(" -> ".join(caminho))

    print("\nItens que dropam de Vaca:")
    drops = find(g, subject="cow", predicate="drops")
    for d in drops:
        print(f"- {d.target_name}")

    print("\nRemovendo o 'creeper'...")
    g.remove_entity("creeper")
    print(f"Nós restantes: {len(g.entities)}")

    to_dot(g, "grafo_final.dot")

if __name__ == "__main__":
    main()