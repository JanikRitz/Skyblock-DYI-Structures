execute if block ~ ~ ~ minecraft:chest run scoreboard players add #camp_chest sb.camp 1
execute if block ~ ~ ~ minecraft:chest unless block ~ ~ ~ minecraft:chest[type=single] run scoreboard players set #ok sb.camp 0
execute if entity @s[tag=sb.camp.binding] if block ~ ~ ~ minecraft:chest[type=single] run function skyblock:camp/bind_chest_spot
execute if block ~ ~ ~ minecraft:crafting_table run scoreboard players add #camp_crafting sb.camp 1
execute if block ~ ~ ~ minecraft:furnace run scoreboard players add #camp_furnace sb.camp 1
