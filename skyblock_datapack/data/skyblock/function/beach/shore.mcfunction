# Sand would fall without support, so the sea first washes a stone below it.
execute if block ~ ~ ~ minecraft:cobblestone if block ~ ~-1 ~ #minecraft:replaceable run setblock ~ ~-1 ~ minecraft:cobblestone
execute if block ~ ~ ~ minecraft:cobblestone run return run setblock ~ ~ ~ minecraft:sand

# Dug-out cells slowly fill up again, so the beach stays renewable.
execute if block ~ ~ ~ #minecraft:replaceable run setblock ~ ~ ~ minecraft:cobblestone
