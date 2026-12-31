scoreboard players add #ray sb.pa 1
execute if block ~ ~ ~ minecraft:oak_fence_gate[open=false] align xyz positioned ~.5 ~.5 ~.5 run return run function skyblock:pasture/place
execute if score #ray sb.pa matches ..60 positioned ^ ^ ^0.1 run function skyblock:pasture/raycast
