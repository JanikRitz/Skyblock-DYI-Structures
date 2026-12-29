execute align xyz run tp @s ~ ~ ~
tag @s add sb.camp.on
scoreboard players set #camp sb.camp 1
advancement grant @a[distance=..24] only skyblock:guide/abandoned_camp

playsound minecraft:block.beacon.activate block @a[distance=..24] ~ ~ ~ 1 1.4
function skyblock:camp/restock_area
execute if entity @s[tag=sb.camp.bound] run title @a[distance=..24] subtitle {"text":"The camp chest now restocks supplies","color":"green"}
execute unless entity @s[tag=sb.camp.bound] run title @a[distance=..24] subtitle {"text":"Add one single chest nearby for supplies","color":"yellow"}
title @a[distance=..24] title {"text":"Abandoned Camp Restored","color":"gold"}
