schedule function skyblock:pasture/tick 100t replace

# Releases dismantled pens and retries animals that are still waiting for a clear pen.
execute as @e[type=minecraft:marker,tag=sb.pa.pen] at @s run function skyblock:pasture/generated/keep
function skyblock:pasture/sync
