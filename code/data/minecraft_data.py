def load(graph):
    from ..core.entity import Entity
    from ..core.relation import Relation

    entidades = [
        "oak_log", "oak_planks", "stick", "crafting_table", "furnace", "chest", "torch",
        "cobblestone", "stone", "coal_ore", "coal", "charcoal", "iron_ore", "iron_ingot", 
        "gold_ore", "gold_ingot", "diamond_ore", "diamond", "emerald_ore", "emerald", 
        "redstone_ore", "redstone", "lapis_ore", "lapis_lazuli", "netherite_scrap", "netherite_ingot",
        "wooden_pickaxe", "wooden_sword", "wooden_axe", "wooden_shovel", "wooden_hoe",
        "stone_pickaxe", "stone_sword", "stone_axe", "stone_shovel", "stone_hoe",
        "iron_pickaxe", "iron_sword", "iron_axe", "iron_shovel", "iron_hoe",
        "diamond_pickaxe", "diamond_sword", "diamond_axe", "diamond_shovel", "diamond_hoe",
        "netherite_pickaxe", "netherite_sword",
        "leather", "leather_helmet", "leather_chestplate", "leather_leggings", "leather_boots",
        "iron_helmet", "iron_chestplate", "iron_leggings", "iron_boots",
        "diamond_helmet", "diamond_chestplate", "diamond_leggings", "diamond_boots",
        "wheat_seeds", "wheat", "bread", "apple", "golden_apple", "carrot", "golden_carrot", 
        "bucket", "water_bucket", "lava_bucket", "obsidian", "flint", "gravel", "flint_and_steel",
        "zombie", "skeleton", "creeper", "spider", "enderman", "cow", "pig", "sheep",
        "rotten_flesh", "bone", "string", "gunpowder", "ender_pearl", "raw_beef", "cooked_beef", 
        "raw_porkchop", "cooked_porkchop", "wool",
        "anvil", "enchanting_table", "book", "paper", "sugar_cane", "glass", "sand", "tnt"
    ]
    
    for e in entidades:
        graph.add_entity(Entity(e, "Item"))

    graph.add_relation(Relation("oak_log", "crafts_into", "oak_planks", {"qtd": 4}))
    graph.add_relation(Relation("oak_planks", "crafts_into", "stick", {"qtd": 4}))
    graph.add_relation(Relation("oak_planks", "crafts_into", "crafting_table", {"qtd": 4}))
    graph.add_relation(Relation("oak_planks", "crafts_into", "chest", {"qtd": 8}))
    graph.add_relation(Relation("coal", "crafts_into", "torch", {"qtd": 4}))
    graph.add_relation(Relation("sand", "smelts_into", "glass", {"station": "furnace"}))
    graph.add_relation(Relation("cobblestone", "crafts_into", "furnace", {"qtd": 8}))
    graph.add_relation(Relation("oak_log", "smelts_into", "charcoal", {"station": "furnace"}))

    tiers = [
        ("oak_planks", "wooden"),
        ("cobblestone", "stone"),
        ("iron_ingot", "iron"),
        ("diamond", "diamond")
    ]
    
    for material, prefixo in tiers:
        for ferramenta in ["pickaxe", "sword", "axe", "shovel", "hoe"]:
            item_final = f"{prefixo}_{ferramenta}"
            graph.add_relation(Relation(material, "crafts_into", item_final))
            graph.add_relation(Relation("stick", "crafts_into", item_final))
            graph.add_relation(Relation(item_final, "requires_station", "crafting_table"))

    for ferramenta in ["pickaxe", "sword"]:
        item_final = f"netherite_{ferramenta}"
        graph.add_relation(Relation("diamond", "crafts_into", item_final))
        graph.add_relation(Relation("netherite_ingot", "crafts_into", item_final))
        graph.add_relation(Relation(item_final, "requires_station", "crafting_table"))

    graph.add_relation(Relation("wooden_pickaxe", "mines", "stone"))
    graph.add_relation(Relation("stone_pickaxe", "mines", "iron_ore"))
    graph.add_relation(Relation("stone_pickaxe", "mines", "lapis_ore"))
    graph.add_relation(Relation("iron_pickaxe", "mines", "diamond_ore"))
    graph.add_relation(Relation("iron_pickaxe", "mines", "gold_ore"))
    graph.add_relation(Relation("iron_pickaxe", "mines", "emerald_ore"))
    graph.add_relation(Relation("iron_pickaxe", "mines", "redstone_ore"))
    
    graph.add_relation(Relation("coal", "drops_from", "coal_ore"))
    graph.add_relation(Relation("diamond", "drops_from", "diamond_ore"))
    graph.add_relation(Relation("emerald", "drops_from", "emerald_ore"))
    graph.add_relation(Relation("redstone", "drops_from", "redstone_ore"))
    graph.add_relation(Relation("lapis_lazuli", "drops_from", "lapis_ore"))
    graph.add_relation(Relation("iron_ore", "smelts_into", "iron_ingot", {"station": "furnace"}))
    graph.add_relation(Relation("gold_ore", "smelts_into", "gold_ingot", {"station": "furnace"}))
    graph.add_relation(Relation("netherite_scrap", "smelts_into", "netherite_ingot", {"station": "furnace"}))

    for material, prefixo in [("leather", "leather"), ("iron_ingot", "iron"), ("diamond", "diamond")]:
        for peca in ["helmet", "chestplate", "leggings", "boots"]:
            armadura = f"{prefixo}_{peca}"
            graph.add_relation(Relation(material, "crafts_into", armadura))
            graph.add_relation(Relation(armadura, "requires_station", "crafting_table"))

    graph.add_relation(Relation("wheat_seeds", "grows_into", "wheat"))
    graph.add_relation(Relation("wheat", "crafts_into", "bread"))
    graph.add_relation(Relation("gold_ingot", "crafts_into", "golden_apple"))
    graph.add_relation(Relation("apple", "crafts_into", "golden_apple"))
    graph.add_relation(Relation("gold_ingot", "crafts_into", "golden_carrot"))
    graph.add_relation(Relation("carrot", "crafts_into", "golden_carrot"))
    
    graph.add_relation(Relation("iron_ingot", "crafts_into", "bucket", {"qtd": 3}))
    graph.add_relation(Relation("bucket", "collects", "water_bucket"))
    graph.add_relation(Relation("bucket", "collects", "lava_bucket"))
    graph.add_relation(Relation("water_bucket", "creates", "obsidian"))
    graph.add_relation(Relation("gravel", "drops_from", "flint"))
    graph.add_relation(Relation("iron_ingot", "crafts_into", "flint_and_steel"))
    graph.add_relation(Relation("flint", "crafts_into", "flint_and_steel"))
    
    graph.add_relation(Relation("zombie", "drops", "rotten_flesh"))
    graph.add_relation(Relation("skeleton", "drops", "bone"))
    graph.add_relation(Relation("spider", "drops", "string"))
    graph.add_relation(Relation("creeper", "drops", "gunpowder"))
    graph.add_relation(Relation("enderman", "drops", "ender_pearl"))
    graph.add_relation(Relation("cow", "drops", "raw_beef"))
    graph.add_relation(Relation("cow", "drops", "leather"))
    graph.add_relation(Relation("pig", "drops", "raw_porkchop"))
    graph.add_relation(Relation("sheep", "drops", "wool"))
    
    graph.add_relation(Relation("raw_beef", "smelts_into", "cooked_beef", {"station": "furnace"}))
    graph.add_relation(Relation("raw_porkchop", "smelts_into", "cooked_porkchop", {"station": "furnace"}))

    graph.add_relation(Relation("sugar_cane", "crafts_into", "paper", {"qtd": 3}))
    graph.add_relation(Relation("paper", "crafts_into", "book"))
    graph.add_relation(Relation("diamond", "crafts_into", "enchanting_table", {"qtd": 2}))
    graph.add_relation(Relation("obsidian", "crafts_into", "enchanting_table", {"qtd": 4}))
    graph.add_relation(Relation("iron_ingot", "crafts_into", "anvil", {"qtd": 31}))
    
    graph.add_relation(Relation("gunpowder", "crafts_into", "tnt", {"qtd": 5}))
    graph.add_relation(Relation("sand", "crafts_into", "tnt", {"qtd": 4}))

 
    graph.add_relation(Relation("diamond_pickaxe", "requires_tool", "iron_pickaxe"))
    graph.add_relation(Relation("iron_pickaxe", "requires_tool", "stone_pickaxe"))
    graph.add_relation(Relation("stone_pickaxe", "requires_tool", "wooden_pickaxe"))