scoreboard players set #occupied_here sb.pa 0
execute positioned ~ ~ ~ if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] run scoreboard players set #occupied_here sb.pa 1
execute positioned ~ ~ ~-1 if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] run scoreboard players set #occupied_here sb.pa 1
execute positioned ~ ~ ~-2 if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] run scoreboard players set #occupied_here sb.pa 1
execute positioned ~ ~ ~-3 if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] run scoreboard players set #occupied_here sb.pa 1
execute positioned ~-1 ~ ~ if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] run scoreboard players set #occupied_here sb.pa 1
execute positioned ~-1 ~ ~-1 if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] run scoreboard players set #occupied_here sb.pa 1
execute positioned ~-1 ~ ~-2 if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] run scoreboard players set #occupied_here sb.pa 1
execute positioned ~-1 ~ ~-3 if entity @e[type=minecraft:marker,tag=sb.pa.floor,distance=..0.5] run scoreboard players set #occupied_here sb.pa 1
