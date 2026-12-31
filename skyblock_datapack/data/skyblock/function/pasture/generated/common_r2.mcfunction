scoreboard players set #floor sb.pa 0
scoreboard players set #support sb.pa 0
scoreboard players set #fence sb.pa 0
scoreboard players set #gate sb.pa 0
scoreboard players set #trough sb.pa 0
scoreboard players set #water sb.pa 0
scoreboard players set #interior sb.pa 0
execute unless block ~1 ~ ~2 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~1 ~ ~1 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~1 ~ ~ #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~1 ~ ~-1 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~1 ~ ~-2 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~1 ~ ~-3 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~1 ~ ~-4 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~1 ~1 ~1 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~1 ~1 ~ minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~1 ~1 ~-1 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~1 ~1 ~-2 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~1 ~1 ~-3 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~1 ~1 ~-4 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~ ~ ~2 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~ ~ ~1 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~ ~ ~ #skyblock:pasture_floor run scoreboard players add #floor sb.pa 1
execute unless block ~ ~ ~-1 #skyblock:pasture_floor run scoreboard players add #floor sb.pa 1
execute unless block ~ ~ ~-2 #skyblock:pasture_floor run scoreboard players add #floor sb.pa 1
execute unless block ~ ~ ~-3 #skyblock:pasture_floor run scoreboard players add #floor sb.pa 1
execute unless block ~ ~ ~-4 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~ ~1 ~1 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~ ~1 ~-4 minecraft:oak_fence_gate[facing=south,open=false] unless block ~ ~1 ~-4 minecraft:oak_fence_gate[facing=north,open=false] run scoreboard players add #gate sb.pa 1
execute unless block ~-1 ~ ~2 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-1 ~ ~1 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-1 ~ ~ #skyblock:pasture_floor run scoreboard players add #floor sb.pa 1
execute unless block ~-1 ~ ~-1 #skyblock:pasture_floor run scoreboard players add #floor sb.pa 1
execute unless block ~-1 ~ ~-2 #skyblock:pasture_floor run scoreboard players add #floor sb.pa 1
execute unless block ~-1 ~ ~-3 #skyblock:pasture_floor run scoreboard players add #floor sb.pa 1
execute unless block ~-1 ~ ~-4 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-1 ~1 ~1 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~-1 ~1 ~-4 minecraft:oak_fence_gate[facing=south,open=false] unless block ~-1 ~1 ~-4 minecraft:oak_fence_gate[facing=north,open=false] run scoreboard players add #gate sb.pa 1
execute unless block ~-2 ~ ~2 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-2 ~ ~1 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-2 ~ ~ #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-2 ~ ~-1 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-2 ~ ~-2 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-2 ~ ~-3 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-2 ~ ~-4 #skyblock:pasture_support run scoreboard players add #support sb.pa 1
execute unless block ~-2 ~1 ~1 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~-2 ~1 ~ minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~-2 ~1 ~-1 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~-2 ~1 ~-2 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~-2 ~1 ~-3 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~-2 ~1 ~-4 minecraft:oak_fence run scoreboard players add #fence sb.pa 1
execute unless block ~ ~1 ~ minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~ ~1 ~-1 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~ ~1 ~-2 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~ ~1 ~-3 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~ ~2 ~ minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~ ~2 ~-1 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~ ~2 ~-2 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~ ~2 ~-3 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~-1 ~1 ~ minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~-1 ~1 ~-1 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~-1 ~1 ~-2 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~-1 ~1 ~-3 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~-1 ~2 ~ minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~-1 ~2 ~-1 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~-1 ~2 ~-2 minecraft:air run scoreboard players add #interior sb.pa 1
execute unless block ~-1 ~2 ~-3 minecraft:air run scoreboard players add #interior sb.pa 1
function skyblock:pasture/generated/trough_r2
execute if score #trough_variant sb.pa matches 0 run function skyblock:pasture/generated/trough_0_r2
execute if score #trough_variant sb.pa matches 1 run function skyblock:pasture/generated/trough_1_r2
execute if score #trough_variant sb.pa matches 2 run function skyblock:pasture/generated/trough_2_r2
execute if score #trough_variant sb.pa matches 3 run function skyblock:pasture/generated/trough_3_r2
