scoreboard players add #ray sb.ru 1
execute if block ~ ~ ~ minecraft:loom align xyz positioned ~.5 ~.5 ~.5 run return run function skyblock:ruins/place
execute if score #ray sb.ru matches ..300 positioned ^ ^ ^0.02 run function skyblock:ruins/raycast
