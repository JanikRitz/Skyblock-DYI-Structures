scoreboard players add #ray sb.camp 1
execute if block ~ ~ ~ minecraft:campfire run return run execute align xyz positioned ~.5 ~.5 ~.5 run function skyblock:camp/mark
execute if score #ray sb.camp matches 12.. run return run title @s actionbar {"text":"Could not find the placed campfire","color":"yellow"}
execute positioned ^ ^ ^0.5 run function skyblock:camp/raycast
