from django.core.management.base import BaseCommand
from apps.core.neo4j_nodes import IngredientNode, EffectNode
from uuid import uuid4

class Command(BaseCommand):
    help = 'Seeds the database with BOTW ingredients'

    def handle(self, *args, **options):
        ingredients = [
            # VIDA
            {"name": "Apple", "rarity": "food", "icon": "🍎", "effects": [{"type": "health", "power": 0.5, "duration": 0}]},
            {"name": "Hylian Herb", "rarity": "food", "icon": "🌿", "effects": [{"type": "health", "power": 0.5, "duration": 0}]},
            {"name": "Hearty Radish", "rarity": "food", "icon": "🥕", "effects": [{"type": "health", "power": 4.0, "duration": 0}, {"type": "hearty", "power": 1.0, "duration": 0}]},
            {"name": "Raw Meat", "rarity": "food", "icon": "🥩", "effects": [{"type": "health", "power": 1.0, "duration": 0}]},
            {"name": "Raw Prime Meat", "rarity": "food", "icon": "🍖", "effects": [{"type": "health", "power": 2.0, "duration": 0}]},
            {"name": "Hyrule Bass", "rarity": "food", "icon": "🐟", "effects": [{"type": "health", "power": 2.0, "duration": 0}]},
            {"name": "Hearty Bass", "rarity": "food", "icon": "🐠", "effects": [{"type": "health", "power": 4.0, "duration": 0}, {"type": "hearty", "power": 1.0, "duration": 0}]},
            
            # STAMINA
            {"name": "Stamella Shroom", "rarity": "food", "icon": "🍄", "effects": [{"type": "health", "power": 0.5, "duration": 0}, {"type": "stamina_up", "power": 1.0, "duration": 30}]},
            {"name": "Endura Carrot", "rarity": "food", "icon": "🥕", "effects": [{"type": "stamina_up", "power": 2.0, "duration": 60}]},
            {"name": "Fleet-Lotus Seeds", "rarity": "food", "icon": "🗳️", "effects": [{"type": "stamina_up", "power": 1.0, "duration": 30}]},
            {"name": "Swift Violet", "rarity": "food", "icon": "🌸", "effects": [{"type": "speed_up", "power": 1.0, "duration": 60}]},
            
            # FRÍO
            {"name": "Spicy Pepper", "rarity": "food", "icon": "🌶️", "effects": [{"type": "cold_resist", "power": 1.0, "duration": 150}]},
            {"name": "Sunshroom", "rarity": "food", "icon": "🍄", "effects": [{"type": "health", "power": 0.5, "duration": 0}, {"type": "cold_resist", "power": 1.0, "duration": 150}]},
            {"name": "Warm Darner", "rarity": "elixir", "icon": "🦋", "effects": [{"type": "cold_resist", "power": 1.0, "duration": 300}]},
            {"name": "Shard of Dinraal's Fang", "rarity": "rare", "icon": "💎", "effects": [{"type": "cold_resist", "power": 3.0, "duration": 1800}]},

            # CALOR
            {"name": "Cool Safflina", "rarity": "food", "icon": "🌸", "effects": [{"type": "heat_resist", "power": 1.0, "duration": 150}]},
            {"name": "Chillshroom", "rarity": "food", "icon": "🍄", "effects": [{"type": "health", "power": 0.5, "duration": 0}, {"type": "heat_resist", "power": 1.0, "duration": 150}]},
            {"name": "Winterwing Butterfly", "rarity": "elixir", "icon": "🦋", "effects": [{"type": "heat_resist", "power": 1.0, "duration": 300}]},

            # ATAQUE
            {"name": "Mighty Bananas", "rarity": "food", "icon": "🍌", "effects": [{"type": "attack_up", "power": 1.0, "duration": 50}]},
            {"name": "Razorshroom", "rarity": "food", "icon": "🍄", "effects": [{"type": "health", "power": 0.5, "duration": 0}, {"type": "attack_up", "power": 1.0, "duration": 50}]},
            {"name": "Mighty Thistle", "rarity": "food", "icon": "🌱", "effects": [{"type": "attack_up", "power": 1.0, "duration": 50}]},
            {"name": "Lynel Horn", "rarity": "monster", "icon": "😈", "effects": [{"type": "attack_up", "power": 3.0, "duration": 180}]},

            # ELÉCTRICO
            {"name": "Electric Safflina", "rarity": "food", "icon": "🌸", "effects": [{"type": "shock_resist", "power": 1.0, "duration": 150}]},
            {"name": "Voltfin Trout", "rarity": "food", "icon": "🐟", "effects": [{"type": "health", "power": 1.0, "duration": 0}, {"type": "shock_resist", "power": 1.0, "duration": 150}]},
            {"name": "Thunderwing Butterfly", "rarity": "elixir", "icon": "🦋", "effects": [{"type": "shock_resist", "power": 1.0, "duration": 300}]},

            # MONSTRUO
            {"name": "Bokoblin Horn", "rarity": "monster", "icon": "🦴", "effects": []},
            {"name": "Moblin Horn", "rarity": "monster", "icon": "🦴", "effects": []},
            {"name": "Chuchu Jelly", "rarity": "monster", "icon": "💧", "effects": []},
            {"name": "Keese Eyeball", "rarity": "monster", "icon": "👁️", "effects": []},
            {"name": "Lizalfos Tail", "rarity": "monster", "icon": "🦎", "effects": []},
        ]

        for data in ingredients:
            ing_node = IngredientNode.nodes.get_or_none(name=data["name"])
            if not ing_node:
                ing_node = IngredientNode(
                    uid=str(uuid4()),
                    name=data["name"],
                    rarity=data["rarity"],
                    icon=data["icon"],
                    description=f"Ingrediente: {data['name']}"
                ).save()
            
            for eff in data["effects"]:
                eff_node = EffectNode.nodes.get_or_none(type=eff["type"])
                if not eff_node:
                    eff_node = EffectNode(
                        type=eff["type"],
                        power=eff["power"],
                        duration=eff["duration"]
                    ).save()
                ing_node.effects.connect(eff_node)
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded ingredients'))
