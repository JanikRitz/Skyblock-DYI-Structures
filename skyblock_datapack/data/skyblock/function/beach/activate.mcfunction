function skyblock:beach/generated/start
playsound minecraft:block.beacon.activate block @a[distance=..24] ~ ~ ~ 1 1.4
playsound minecraft:ambient.underwater.enter block @a[distance=..24] ~ ~ ~ 1 1

# The plants and the first turtles are given once per world.
execute unless score #founded sb.be matches 1 run return run function skyblock:beach/found
title @a[distance=..24] actionbar {"text":"Beach activated","color":"gold"}
