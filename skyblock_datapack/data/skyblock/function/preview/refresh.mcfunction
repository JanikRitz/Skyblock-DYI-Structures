# The preview ends with its anchor block.
execute if entity @s[tag=sb.pv.beach] unless block ~ ~ ~ minecraft:barrel run return run kill @s
execute if entity @s[tag=sb.pv.ruins] unless block ~ ~ ~ minecraft:loom run return run kill @s
execute if entity @s[tag=sb.pv.village] unless block ~ ~ ~ #minecraft:wooden_doors run return run kill @s
execute if entity @s[tag=sb.pv.pasture] unless block ~ ~ ~ minecraft:oak_fence_gate run return run kill @s
execute unless entity @a[distance=..48] run return 0

# Check again as the nearest player: this shows what is left or activates the finished build.
tag @s remove sb.pv.live
execute if entity @s[tag=sb.pv.beach] as @p[distance=..48] run function skyblock:beach/place
execute if entity @s[tag=sb.pv.ruins] as @p[distance=..48] run function skyblock:ruins/place
execute if entity @s[tag=sb.pv.village] as @p[distance=..48] run function skyblock:village/place
execute if entity @s[tag=sb.pv.pasture] as @p[distance=..48] run function skyblock:pasture/place
execute unless entity @s[tag=sb.pv.live] run kill @s
