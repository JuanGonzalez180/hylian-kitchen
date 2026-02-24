// This file is a fallback/alternative for seed_ingredients.py
// Using MERGE to ensure idempotency as requested

UNWIND [
  {name: 'Apple', rarity: 'food', icon: '🍎', description: 'Manzana común', effects: [{type: 'health', power: 0.5, duration: 0}]},
  {name: 'Hylian Herb', rarity: 'food', icon: '🌿', description: 'Hierba de Hyrule', effects: [{type: 'health', power: 0.5, duration: 0}]},
  {name: 'Spicy Pepper', rarity: 'food', icon: '🌶️', description: 'Chile abrasuave', effects: [{type: 'cold_resist', power: 1.0, duration: 150}]}
] AS ing_data
MERGE (i:IngredientNode {name: ing_data.name})
SET i.rarity = ing_data.rarity, i.icon = ing_data.icon, i.description = ing_data.description, i.uid = apoc.create.uuid()
WITH i, ing_data
UNWIND ing_data.effects AS eff_data
MERGE (e:EffectNode {type: eff_data.type})
SET e.power = eff_data.power, e.duration = eff_data.duration
MERGE (i)-[:HAS_EFFECT]->(e);
