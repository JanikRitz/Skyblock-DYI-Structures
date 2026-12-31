scoreboard players add #ray sb.be 1
execute if block ~ ~ ~ minecraft:barrel align xyz positioned ~.5 ~.5 ~.5 run return run function skyblock:beach/place
execute if score #ray sb.be matches ..300 positioned ^ ^ ^0.02 run function skyblock:beach/raycast
