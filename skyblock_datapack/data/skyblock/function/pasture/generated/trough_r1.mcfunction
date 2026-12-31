scoreboard players set #trough_miss sb.pa 99
scoreboard players set #v sb.pa 0
execute if block ~-1 ~1 ~2 minecraft:oak_fence[waterlogged=true] run scoreboard players add #v sb.pa 1
execute unless block ~-1 ~ ~3 #skyblock:pasture_support run scoreboard players add #v sb.pa 1
execute unless block ~ ~1 ~3 minecraft:oak_trapdoor[facing=east,open=true] run scoreboard players add #v sb.pa 1
execute unless block ~-1 ~1 ~3 minecraft:oak_stairs[facing=south,half=bottom,shape=straight] run scoreboard players add #v sb.pa 1
execute unless block ~-1 ~1 ~3 minecraft:oak_stairs[waterlogged=true] run scoreboard players add #v sb.pa 1
execute unless block ~-2 ~1 ~3 minecraft:oak_trapdoor[facing=west,open=true] run scoreboard players add #v sb.pa 1
execute if score #v sb.pa < #trough_miss sb.pa run scoreboard players set #trough_variant sb.pa 0
scoreboard players operation #trough_miss sb.pa < #v sb.pa
scoreboard players set #v sb.pa 0
execute if block ~-2 ~1 ~2 minecraft:oak_fence[waterlogged=true] run scoreboard players add #v sb.pa 1
execute unless block ~-2 ~ ~3 #skyblock:pasture_support run scoreboard players add #v sb.pa 1
execute unless block ~-1 ~1 ~3 minecraft:oak_trapdoor[facing=east,open=true] run scoreboard players add #v sb.pa 1
execute unless block ~-2 ~1 ~3 minecraft:oak_stairs[facing=south,half=bottom,shape=straight] run scoreboard players add #v sb.pa 1
execute unless block ~-2 ~1 ~3 minecraft:oak_stairs[waterlogged=true] run scoreboard players add #v sb.pa 1
execute unless block ~-3 ~1 ~3 minecraft:oak_trapdoor[facing=west,open=true] run scoreboard players add #v sb.pa 1
execute if score #v sb.pa < #trough_miss sb.pa run scoreboard players set #trough_variant sb.pa 1
scoreboard players operation #trough_miss sb.pa < #v sb.pa
scoreboard players set #v sb.pa 0
execute unless block ~-1 ~ ~-2 #skyblock:pasture_support run scoreboard players add #v sb.pa 1
execute unless block ~ ~1 ~-2 minecraft:oak_trapdoor[facing=east,open=true] run scoreboard players add #v sb.pa 1
execute unless block ~-1 ~1 ~-2 minecraft:oak_stairs[facing=north,half=bottom,shape=straight] run scoreboard players add #v sb.pa 1
execute unless block ~-1 ~1 ~-2 minecraft:oak_stairs[waterlogged=true] run scoreboard players add #v sb.pa 1
execute unless block ~-2 ~1 ~-2 minecraft:oak_trapdoor[facing=west,open=true] run scoreboard players add #v sb.pa 1
execute if block ~-1 ~1 ~-1 minecraft:oak_fence[waterlogged=true] run scoreboard players add #v sb.pa 1
execute if score #v sb.pa < #trough_miss sb.pa run scoreboard players set #trough_variant sb.pa 2
scoreboard players operation #trough_miss sb.pa < #v sb.pa
scoreboard players set #v sb.pa 0
execute unless block ~-2 ~ ~-2 #skyblock:pasture_support run scoreboard players add #v sb.pa 1
execute unless block ~-1 ~1 ~-2 minecraft:oak_trapdoor[facing=east,open=true] run scoreboard players add #v sb.pa 1
execute unless block ~-2 ~1 ~-2 minecraft:oak_stairs[facing=north,half=bottom,shape=straight] run scoreboard players add #v sb.pa 1
execute unless block ~-2 ~1 ~-2 minecraft:oak_stairs[waterlogged=true] run scoreboard players add #v sb.pa 1
execute unless block ~-3 ~1 ~-2 minecraft:oak_trapdoor[facing=west,open=true] run scoreboard players add #v sb.pa 1
execute if block ~-2 ~1 ~-1 minecraft:oak_fence[waterlogged=true] run scoreboard players add #v sb.pa 1
execute if score #v sb.pa < #trough_miss sb.pa run scoreboard players set #trough_variant sb.pa 3
scoreboard players operation #trough_miss sb.pa < #v sb.pa
