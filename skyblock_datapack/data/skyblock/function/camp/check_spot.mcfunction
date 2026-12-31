execute if block ~ ~ ~ minecraft:chest run scoreboard players add #camp_chest sb.camp 1
execute if block ~ ~ ~ minecraft:chest[type=single] store result score #camp_slots sb.camp run data get block ~ ~ ~ Items
execute if entity @s[tag=sb.camp.binding] if block ~ ~ ~ minecraft:chest[type=single] run function skyblock:camp/bind_chest_spot
execute if block ~ ~ ~ minecraft:crafting_table run scoreboard players add #camp_crafting sb.camp 1
