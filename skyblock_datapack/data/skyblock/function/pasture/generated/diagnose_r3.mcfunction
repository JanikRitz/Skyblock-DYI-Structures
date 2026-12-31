function skyblock:pasture/generated/common_r3
function skyblock:pasture/generated/hints_r3
scoreboard players set #closest_miss sb.pa 99
function skyblock:pasture/generated/feature_cow_r3
execute if score #feature sb.pa < #closest_miss sb.pa run function skyblock:pasture/generated/closest_cow
function skyblock:pasture/generated/feature_pig_r3
execute if score #feature sb.pa < #closest_miss sb.pa run function skyblock:pasture/generated/closest_pig
function skyblock:pasture/generated/feature_sheep_r3
execute if score #feature sb.pa < #closest_miss sb.pa run function skyblock:pasture/generated/closest_sheep
function skyblock:pasture/generated/feature_chicken_r3
execute if score #feature sb.pa < #closest_miss sb.pa run function skyblock:pasture/generated/closest_chicken
function skyblock:pasture/generated/feature_horse_r3
execute if score #feature sb.pa < #closest_miss sb.pa run function skyblock:pasture/generated/closest_horse
function skyblock:pasture/generated/feature_donkey_r3
execute if score #feature sb.pa < #closest_miss sb.pa run function skyblock:pasture/generated/closest_donkey
scoreboard players set #slots sb.pa 0
execute unless block ~-2 ~1 ~1 minecraft:air run scoreboard players add #slots sb.pa 1
execute unless block ~-2 ~2 ~1 minecraft:air run scoreboard players add #slots sb.pa 1
execute unless block ~-2 ~1 ~ minecraft:air run scoreboard players add #slots sb.pa 1
execute unless block ~-2 ~2 ~ minecraft:air run scoreboard players add #slots sb.pa 1
execute unless block ~-2 ~1 ~-1 minecraft:air run scoreboard players add #slots sb.pa 1
execute unless block ~-2 ~2 ~-1 minecraft:air run scoreboard players add #slots sb.pa 1
execute unless block ~-2 ~1 ~-2 minecraft:air run scoreboard players add #slots sb.pa 1
execute unless block ~-2 ~2 ~-2 minecraft:air run scoreboard players add #slots sb.pa 1
execute if score #slots sb.pa matches 0 run scoreboard players set #closest sb.pa 0
execute if score #closest sb.pa matches 1 run function skyblock:pasture/generated/feature_hints_cow_r3
execute if score #closest sb.pa matches 2 run function skyblock:pasture/generated/feature_hints_pig_r3
execute if score #closest sb.pa matches 3 run function skyblock:pasture/generated/feature_hints_sheep_r3
execute if score #closest sb.pa matches 4 run function skyblock:pasture/generated/feature_hints_chicken_r3
execute if score #closest sb.pa matches 5 run function skyblock:pasture/generated/feature_hints_horse_r3
execute if score #closest sb.pa matches 6 run function skyblock:pasture/generated/feature_hints_donkey_r3
function skyblock:pasture/report
