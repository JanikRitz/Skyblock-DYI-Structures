execute align xyz run tp @s ~ ~ ~
tag @s add sb.camp.on
scoreboard players set #camp sb.camp 1
advancement grant @a[distance=..24] only skyblock:guide/abandoned_camp
function skyblock:pasture/sync

playsound minecraft:block.beacon.activate block @a[distance=..24] ~ ~ ~ 1 1.4
function skyblock:camp/bind_chest
execute as @e[type=minecraft:marker,tag=sb.camp.chest,distance=..3,sort=nearest,limit=1] at @s run loot insert ~ ~ ~ loot skyblock:abandoned_camp_reward
function skyblock:camp/restock_area
title @a[distance=..24] subtitle {"text":"Fresh supplies are waiting in the camp chest","color":"green"}
title @a[distance=..24] title {"text":"Abandoned Camp Restored","color":"gold"}
