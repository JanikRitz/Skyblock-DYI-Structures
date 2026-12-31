execute positioned ~ ~ ~ run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]
execute positioned ~ ~ ~-1 run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]
execute positioned ~ ~ ~-2 run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]
execute positioned ~ ~ ~-3 run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]
execute positioned ~-1 ~ ~ run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]
execute positioned ~-1 ~ ~-1 run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]
execute positioned ~-1 ~ ~-2 run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]
execute positioned ~-1 ~ ~-3 run kill @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5]
title @a[distance=..24] actionbar {"text":"Pasture dismantled: its floor is free again","color":"red"}
kill @s
