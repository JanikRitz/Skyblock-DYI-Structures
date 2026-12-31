# Banks inside the pond and the ground below them belong to the player.
execute unless block ~ ~1 ~ #skyblock:beach_water run return 0

execute if block ~ ~ ~ minecraft:cobblestone if block ~ ~-1 ~ #minecraft:replaceable run setblock ~ ~-1 ~ minecraft:cobblestone
execute if block ~ ~ ~ minecraft:cobblestone run return run function skyblock:beach/sediment

execute if block ~ ~ ~ #minecraft:replaceable run setblock ~ ~ ~ minecraft:cobblestone
