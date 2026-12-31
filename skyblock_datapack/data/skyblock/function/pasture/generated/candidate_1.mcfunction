function skyblock:pasture/generated/common_r0
scoreboard players set #miss sb.pa 0
scoreboard players operation #miss sb.pa += #floor sb.pa
scoreboard players operation #miss sb.pa += #support sb.pa
scoreboard players operation #miss sb.pa += #fence sb.pa
scoreboard players operation #miss sb.pa += #gate sb.pa
scoreboard players operation #miss sb.pa += #trough sb.pa
scoreboard players operation #miss sb.pa += #water sb.pa
scoreboard players operation #miss sb.pa += #interior sb.pa
execute if score #miss sb.pa < #best_miss sb.pa run scoreboard players set #best_id sb.pa 1
execute if score #miss sb.pa < #best_miss sb.pa run scoreboard players operation #best_miss sb.pa = #miss sb.pa
execute if score #miss sb.pa matches 0 run function skyblock:pasture/generated/match_1
