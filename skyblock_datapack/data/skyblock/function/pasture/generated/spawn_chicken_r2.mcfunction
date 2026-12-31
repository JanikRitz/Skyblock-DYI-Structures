scoreboard players set #clear sb.pa 1
execute unless block ~ ~1 ~ minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~ ~1 ~-1 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~ ~1 ~-2 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~ ~1 ~-3 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~ ~2 ~ minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~ ~2 ~-1 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~ ~2 ~-2 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~ ~2 ~-3 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~-1 ~1 ~ minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~-1 ~1 ~-1 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~-1 ~1 ~-2 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~-1 ~1 ~-3 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~-1 ~2 ~ minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~-1 ~2 ~-1 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~-1 ~2 ~-2 minecraft:air run scoreboard players set #clear sb.pa 0
execute unless block ~-1 ~2 ~-3 minecraft:air run scoreboard players set #clear sb.pa 0
execute if score #clear sb.pa matches 0 run return 0
execute if score #left_chicken sb.pa matches 1.. positioned ~-0.5 ~0.5 ~-0.5 run function skyblock:pasture/generated/summon_chicken
execute if score #left_chicken sb.pa matches 1.. positioned ~-0.5 ~0.5 ~-2.5 run function skyblock:pasture/generated/summon_chicken
execute if score #left_chicken sb.pa matches ..0 run scoreboard players set #chicken sb.pa 2
