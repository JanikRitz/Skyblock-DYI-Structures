execute if entity @s[tag=sb.camp.on] run return run title @a[distance=..24] actionbar {"text":"Abandoned Camp is already restored","color":"green"}

scoreboard players set #ok sb.camp 1
scoreboard players set #camp_crafting sb.camp 0
scoreboard players set #camp_furnace sb.camp 0

execute unless block ~ ~ ~ minecraft:campfire[lit=true] run scoreboard players set #ok sb.camp 0

# The campfire stands on a cobblestone cross one block below it.
execute unless block ~ ~-1 ~ minecraft:cobblestone run scoreboard players set #ok sb.camp 0
execute unless block ~1 ~-1 ~ minecraft:cobblestone run scoreboard players set #ok sb.camp 0
execute unless block ~-1 ~-1 ~ minecraft:cobblestone run scoreboard players set #ok sb.camp 0
execute unless block ~ ~-1 ~1 minecraft:cobblestone run scoreboard players set #ok sb.camp 0
execute unless block ~ ~-1 ~-1 minecraft:cobblestone run scoreboard players set #ok sb.camp 0

function skyblock:camp/check_floor
function skyblock:camp/check_area
execute unless score #camp_crafting sb.camp matches 1.. run scoreboard players set #ok sb.camp 0
execute unless score #camp_furnace sb.camp matches 1.. run scoreboard players set #ok sb.camp 0

execute if score #ok sb.camp matches 0 run return run title @a[distance=..24] actionbar {"text":"Camp incomplete: check the lit campfire, 5x5 floor, cobblestone cross, crafting table, and furnace","color":"yellow"}

execute if score #ok sb.camp matches 1 run function skyblock:camp/activate
