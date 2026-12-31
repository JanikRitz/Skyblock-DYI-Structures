scoreboard players set #hit sb.pa 0
function skyblock:pasture/generated/feature_cow_r1
execute if score #feature sb.pa matches 0 run scoreboard players set #hit sb.pa 1
function skyblock:pasture/generated/feature_pig_r1
execute if score #feature sb.pa matches 0 run scoreboard players set #hit sb.pa 2
function skyblock:pasture/generated/feature_sheep_r1
execute if score #feature sb.pa matches 0 run scoreboard players set #hit sb.pa 3
function skyblock:pasture/generated/feature_chicken_r1
execute if score #feature sb.pa matches 0 run scoreboard players set #hit sb.pa 4
function skyblock:pasture/generated/feature_horse_r1
execute if score #feature sb.pa matches 0 run scoreboard players set #hit sb.pa 5
function skyblock:pasture/generated/feature_donkey_r1
execute if score #feature sb.pa matches 0 run scoreboard players set #hit sb.pa 6
execute if score #hit sb.pa matches 0 run return 0
function skyblock:pasture/generated/occupied_r1
execute if score #occupied_here sb.pa matches 1 run return run scoreboard players set #occupied sb.pa 1
scoreboard players add #matches sb.pa 1
scoreboard players set #match_id sb.pa 3
scoreboard players operation #match_species sb.pa = #hit sb.pa
