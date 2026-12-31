loot insert ~ ~ ~ loot skyblock:beach_reward
execute rotated as @e[type=minecraft:marker,tag=sb.be,distance=..0.5,limit=1] run summon minecraft:turtle ^ ^-1.5 ^-3
execute rotated as @e[type=minecraft:marker,tag=sb.be,distance=..0.5,limit=1] run summon minecraft:turtle ^ ^-1.5 ^-4
scoreboard players set #founded sb.be 1
function skyblock:beach/sync
title @a[distance=..24] subtitle {"text":"Two turtles came ashore, and plants washed into the barrel","color":"green"}
title @a[distance=..24] title {"text":"The Sea Returns","color":"gold"}
