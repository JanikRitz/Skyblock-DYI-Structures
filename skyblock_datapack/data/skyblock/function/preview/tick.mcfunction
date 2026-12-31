# Block markers last 80 ticks.
schedule function skyblock:preview/tick 80t replace

scoreboard players set #quiet sb.pv 1
execute as @e[type=minecraft:marker,tag=sb.pv] at @s run function skyblock:preview/refresh
scoreboard players set #quiet sb.pv 0
