execute positioned ~ ~-.5 ~ unless entity @e[type=minecraft:marker,tag=sb.camp,distance=..0.1] run return run title @s actionbar {"text":"Abandoned Camp fire must be placed at the tent campsite","color":"yellow"}

execute positioned ~ ~-.5 ~ as @e[type=minecraft:marker,tag=sb.camp,distance=..0.1] at @s run function skyblock:camp/check
