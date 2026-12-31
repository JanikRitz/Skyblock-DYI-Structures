scoreboard players set #beds sb.vi 0
scoreboard players set #chests sb.vi 0
scoreboard players set #slots sb.vi 0
scoreboard players set #lights sb.vi 0
scoreboard players set #bed_miss sb.vi 0
scoreboard players set #chest_miss sb.vi 0
scoreboard players set #light_miss sb.vi 0
execute if block ~-1 ~ ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~ ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~ ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~ ~-1 Items
execute if block ~-1 ~ ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~ ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~ ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~ ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~ ~-1 Items
execute if block ~ ~ ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~ ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~ ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~ ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~ ~-1 Items
execute if block ~1 ~ ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~-1 ~ ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~ ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~ ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~ ~ Items
execute if block ~-1 ~ ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~ ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~ ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~ ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~ ~ Items
execute if block ~ ~ ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~ ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~ ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~ ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~ ~ Items
execute if block ~1 ~ ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~-1 ~ ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~ ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~ ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~ ~1 Items
execute if block ~-1 ~ ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~ ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~ ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~ ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~ ~1 Items
execute if block ~ ~ ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~ ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~ ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~ ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~ ~1 Items
execute if block ~1 ~ ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~-1 ~1 ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~1 ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~1 ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~1 ~-1 Items
execute if block ~-1 ~1 ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~1 ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~1 ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~1 ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~1 ~-1 Items
execute if block ~ ~1 ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~1 ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~1 ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~1 ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~1 ~-1 Items
execute if block ~1 ~1 ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~-1 ~1 ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~1 ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~1 ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~1 ~ Items
execute if block ~-1 ~1 ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~1 ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~1 ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~1 ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~1 ~ Items
execute if block ~ ~1 ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~1 ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~1 ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~1 ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~1 ~ Items
execute if block ~1 ~1 ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~-1 ~1 ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~1 ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~1 ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~1 ~1 Items
execute if block ~-1 ~1 ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~1 ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~1 ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~1 ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~1 ~1 Items
execute if block ~ ~1 ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~1 ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~1 ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~1 ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~1 ~1 Items
execute if block ~1 ~1 ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~-1 ~2 ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~2 ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~2 ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~2 ~-1 Items
execute if block ~-1 ~2 ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~2 ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~2 ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~2 ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~2 ~-1 Items
execute if block ~ ~2 ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~2 ~-1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~2 ~-1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~2 ~-1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~2 ~-1 Items
execute if block ~1 ~2 ~-1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~-1 ~2 ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~2 ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~2 ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~2 ~ Items
execute if block ~-1 ~2 ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~2 ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~2 ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~2 ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~2 ~ Items
execute if block ~ ~2 ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~2 ~ #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~2 ~ minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~2 ~ minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~2 ~ Items
execute if block ~1 ~2 ~ #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~-1 ~2 ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~-1 ~2 ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~-1 ~2 ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~-1 ~2 ~1 Items
execute if block ~-1 ~2 ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~ ~2 ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~ ~2 ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~ ~2 ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~ ~2 ~1 Items
execute if block ~ ~2 ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute if block ~1 ~2 ~1 #minecraft:beds[part=head] run scoreboard players add #beds sb.vi 1
execute if block ~1 ~2 ~1 minecraft:chest run scoreboard players add #chests sb.vi 1
execute if block ~1 ~2 ~1 minecraft:chest[type=single] store result score #slots sb.vi run data get block ~1 ~2 ~1 Items
execute if block ~1 ~2 ~1 #skyblock:village_light run scoreboard players add #lights sb.vi 1
execute unless score #beds sb.vi matches 2.. run scoreboard players set #bed_miss sb.vi 1
execute unless score #chests sb.vi matches 1 run scoreboard players set #chest_miss sb.vi 1
# Only the founding house receives loot and needs the free slots.
execute unless score #founded sb.vi matches 1 if score #slots sb.vi matches 19.. run scoreboard players set #chest_miss sb.vi 1
execute unless score #lights sb.vi matches 1.. run scoreboard players set #light_miss sb.vi 1
