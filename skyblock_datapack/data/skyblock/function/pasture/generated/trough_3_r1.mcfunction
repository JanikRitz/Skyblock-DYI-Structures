execute unless block ~-2 ~ ~-2 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-1 ~1 ~-2 minecraft:oak_trapdoor[facing=east,open=true] run scoreboard players add #trough sb.pa 1
execute unless block ~-2 ~1 ~-2 minecraft:oak_stairs[facing=north,half=bottom,shape=straight] run scoreboard players add #trough sb.pa 1
execute unless block ~-2 ~1 ~-2 minecraft:oak_stairs[waterlogged=true] run scoreboard players add #water sb.pa 1
execute unless block ~-3 ~1 ~-2 minecraft:oak_trapdoor[facing=west,open=true] run scoreboard players add #trough sb.pa 1
execute if block ~-2 ~1 ~-1 minecraft:oak_fence[waterlogged=true] run scoreboard players add #water sb.pa 1
