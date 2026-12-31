execute if entity @s[tag=sb.camp.on] run return run title @a[distance=..24] actionbar {"text":"Abandoned Camp is already restored","color":"green"}

scoreboard players set #ok sb.camp 1
scoreboard players set #camp_chest sb.camp 0
scoreboard players set #camp_slots sb.camp 0
scoreboard players set #camp_crafting sb.camp 0

execute unless block ~ ~ ~ minecraft:campfire[lit=true] run scoreboard players set #ok sb.camp 0

function skyblock:camp/check_area
execute unless score #camp_chest sb.camp matches 1 run scoreboard players set #ok sb.camp 0
# The one-off reward needs three free slots.
execute if score #camp_slots sb.camp matches 25.. run scoreboard players set #ok sb.camp 0
execute unless score #camp_crafting sb.camp matches 1.. run scoreboard players set #ok sb.camp 0
execute positioned ~-2 ~ ~-2 unless entity @e[type=minecraft:cushion,nbt={color:"red"},dx=4,dy=0,dz=4] run scoreboard players set #ok sb.camp 0

execute if score #ok sb.camp matches 0 run return run title @a[distance=..24] actionbar {"text":"Camp incomplete: needs a crafting table, a red cushion and one single chest with 3 free slots nearby","color":"yellow"}

execute if score #ok sb.camp matches 1 run function skyblock:camp/activate
