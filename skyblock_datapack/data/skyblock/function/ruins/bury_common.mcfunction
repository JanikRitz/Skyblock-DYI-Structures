# Unsupported gravel would fall and break the find.
execute if block ~ ~ ~ minecraft:gravel unless block ~ ~-1 ~ #minecraft:replaceable run setblock ~ ~ ~ minecraft:suspicious_gravel{LootTable:"minecraft:archaeology/trail_ruins_common"}
