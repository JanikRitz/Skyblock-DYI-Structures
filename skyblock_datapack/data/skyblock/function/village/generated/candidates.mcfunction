function skyblock:village/generated/check_r0
execute if score #miss sb.vi < #best sb.vi run scoreboard players set #best_id sb.vi 0
scoreboard players operation #best sb.vi < #miss sb.vi
function skyblock:village/generated/check_r1
execute if score #miss sb.vi < #best sb.vi run scoreboard players set #best_id sb.vi 1
scoreboard players operation #best sb.vi < #miss sb.vi
function skyblock:village/generated/check_r2
execute if score #miss sb.vi < #best sb.vi run scoreboard players set #best_id sb.vi 2
scoreboard players operation #best sb.vi < #miss sb.vi
function skyblock:village/generated/check_r3
execute if score #miss sb.vi < #best sb.vi run scoreboard players set #best_id sb.vi 3
scoreboard players operation #best sb.vi < #miss sb.vi
