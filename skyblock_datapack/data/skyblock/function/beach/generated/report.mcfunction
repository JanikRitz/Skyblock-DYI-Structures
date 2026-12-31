execute if score #dock sb.be matches 1.. run tellraw @s [{"text":" - Dock: planks or fences missing, or no shore below its end: ","color":"gray"},{"score":{"name":"#dock","objective":"sb.be"}}]
execute if score #shore sb.be matches 1.. run tellraw @s [{"text":" - Shore: cobblestone missing: ","color":"gray"},{"score":{"name":"#shore","objective":"sb.be"}}]
execute if score #seabed sb.be matches 1.. run tellraw @s [{"text":" - Seabed below the water: cobblestone missing: ","color":"gray"},{"score":{"name":"#seabed","objective":"sb.be"}}]
execute if score #water sb.be matches 1.. run tellraw @s [{"text":" - Water sources missing: ","color":"gray"},{"score":{"name":"#water","objective":"sb.be"}}]
