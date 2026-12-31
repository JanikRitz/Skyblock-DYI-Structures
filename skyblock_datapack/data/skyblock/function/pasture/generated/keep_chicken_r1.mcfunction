execute unless loaded ~2 ~ ~-2 run return 0
execute unless loaded ~2 ~ ~3 run return 0
execute unless loaded ~-4 ~ ~-2 run return 0
execute unless loaded ~-4 ~ ~3 run return 0
scoreboard players set #keep sb.pa 0
execute unless block ~2 ~ ~-1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~1 ~ ~-1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~ ~ ~-1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~-1 ~ ~-1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~-2 ~ ~-1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~-3 ~ ~-1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~-4 ~ ~-1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~1 ~1 ~-1 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~ ~1 ~-1 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-1 ~1 ~-1 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-2 ~1 ~-1 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-3 ~1 ~-1 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-4 ~1 ~-1 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~2 ~ ~ #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~1 ~ ~ #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~ ~ ~ #skyblock:pasture_floor run scoreboard players add #keep sb.pa 1
execute unless block ~-1 ~ ~ #skyblock:pasture_floor run scoreboard players add #keep sb.pa 1
execute unless block ~-2 ~ ~ #skyblock:pasture_floor run scoreboard players add #keep sb.pa 1
execute unless block ~-3 ~ ~ #skyblock:pasture_floor run scoreboard players add #keep sb.pa 1
execute unless block ~-4 ~ ~ #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~1 ~1 ~ minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-4 ~1 ~ minecraft:oak_fence_gate[facing=east] unless block ~-4 ~1 ~ minecraft:oak_fence_gate[facing=west] run scoreboard players add #keep sb.pa 1
execute unless block ~2 ~ ~1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~1 ~ ~1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~ ~ ~1 #skyblock:pasture_floor run scoreboard players add #keep sb.pa 1
execute unless block ~-1 ~ ~1 #skyblock:pasture_floor run scoreboard players add #keep sb.pa 1
execute unless block ~-2 ~ ~1 #skyblock:pasture_floor run scoreboard players add #keep sb.pa 1
execute unless block ~-3 ~ ~1 #skyblock:pasture_floor run scoreboard players add #keep sb.pa 1
execute unless block ~-4 ~ ~1 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~1 ~1 ~1 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-4 ~1 ~1 minecraft:oak_fence_gate[facing=east] unless block ~-4 ~1 ~1 minecraft:oak_fence_gate[facing=west] run scoreboard players add #keep sb.pa 1
execute unless block ~2 ~ ~2 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~1 ~ ~2 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~ ~ ~2 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~-1 ~ ~2 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~-2 ~ ~2 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~-3 ~ ~2 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~-4 ~ ~2 #skyblock:pasture_support run scoreboard players add #keep sb.pa 1
execute unless block ~1 ~1 ~2 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~ ~1 ~2 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-1 ~1 ~2 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-2 ~1 ~2 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-3 ~1 ~2 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
execute unless block ~-4 ~1 ~2 minecraft:oak_fence run scoreboard players add #keep sb.pa 1
function skyblock:pasture/generated/trough_r1
scoreboard players operation #keep sb.pa += #trough_miss sb.pa
function skyblock:pasture/generated/feature_keep_chicken_r1
scoreboard players operation #keep sb.pa += #feature sb.pa
execute if score #keep sb.pa matches 1.. run return run function skyblock:pasture/generated/release_r1
execute if score #chicken sb.pa matches 1 run function skyblock:pasture/generated/spawn_chicken_r1
