scoreboard players add #ray sb.ms 1
execute if block ~ ~ ~ minecraft:lodestone run return run execute align xyz positioned ~.5 ~.5 ~.5 run function skyblock:mineshaft/mark
execute if score #ray sb.ms matches 300.. run return 0
# Small steps: the crosshair may only clip a corner of the new lodestone.
execute positioned ^ ^ ^0.02 run function skyblock:mineshaft/raycast
