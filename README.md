# Minecraft Knowledge Graph 🧱🌳

## About the project:
- **A pure Python Knowledge Graph engine built from scratch.**
- **101 nodes and 144 edges modeling Minecraft's crafting tree, loot tables, and tool progression.**
- **Includes BFS for shortest path, pattern matching, and Graphviz visualization.**

## What it does:
-  **Crafting Logic:** Finds the exact path from an `oak_log` to a `diamond_pickaxe`.
-  **Loot Tables:** Discover what drops from a `cow`, `creeper`, or `zombie`.
-  **Graph Manipulation:** Add and remove entities/relations with cascading updates.
-  **Visualizer:** Exports the graph to SVG using Graphviz.

## How to run it:
1. Make sure you have Python 3 installed.
2. (Optional) For the visualizer, install Graphviz: `sudo pacman -S graphviz`
3. Run the main script:
```bash
python main.py
