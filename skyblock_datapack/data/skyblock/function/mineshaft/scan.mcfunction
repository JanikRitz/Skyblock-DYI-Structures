schedule function skyblock:mineshaft/scan 20t replace

execute as @e[type=minecraft:marker,tag=sb.ms] at @s run function skyblock:mineshaft/scan_marker

# The trail ruins need any active mineshaft, including ones from before this flag existed.
execute if entity @e[type=minecraft:marker,tag=sb.ms.on,limit=1] run scoreboard players set #done sb.ms 1
