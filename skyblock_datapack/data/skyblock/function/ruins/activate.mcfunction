function skyblock:ruins/generated/start
playsound minecraft:block.beacon.activate block @a[distance=..24] ~ ~ ~ 1 1.4

# Only the first ruin in the world starts with finds, so replacing the loom cannot farm them.
execute unless score #founded sb.ru matches 1 run return run function skyblock:ruins/found
title @a[distance=..24] actionbar {"text":"Trail ruins activated","color":"gold"}
