execute if block ~-2 ~1 ~-2 minecraft:oak_fence[waterlogged=true] run scoreboard players add #water sb.pa 1
execute unless block ~-3 ~ ~-2 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-3 ~1 ~-1 minecraft:oak_trapdoor[facing=south,open=true] run scoreboard players add #trough sb.pa 1
execute unless block ~-3 ~1 ~-2 minecraft:oak_stairs[facing=west,half=bottom,shape=straight] run scoreboard players add #trough sb.pa 1
execute unless block ~-3 ~1 ~-2 minecraft:oak_stairs[waterlogged=true] run scoreboard players add #water sb.pa 1
execute unless block ~-3 ~1 ~-3 minecraft:oak_trapdoor[facing=north,open=true] run scoreboard players add #trough sb.pa 1
