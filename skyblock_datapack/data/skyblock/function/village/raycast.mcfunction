scoreboard players add #ray sb.vi 1
execute if block ~ ~ ~ #minecraft:wooden_doors[half=lower] align xyz positioned ~.5 ~.5 ~.5 run return run function skyblock:village/place
execute if block ~ ~ ~ #minecraft:wooden_doors[half=upper] align xyz positioned ~.5 ~-.5 ~.5 run return run function skyblock:village/place
execute if score #ray sb.vi matches ..300 positioned ^ ^ ^0.02 run function skyblock:village/raycast
