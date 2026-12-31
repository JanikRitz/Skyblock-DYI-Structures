# Run by the player at the centre of the gate they just placed.
# Release broken pens first so their floor can be reused.
execute as @e[type=minecraft:marker,tag=sb.pa.pen,distance=..16] at @s run function skyblock:pasture/generated/keep

scoreboard players set #best_miss sb.pa 999
scoreboard players set #best_id sb.pa -1
scoreboard players set #matches sb.pa 0
scoreboard players set #occupied sb.pa 0
function skyblock:pasture/generated/candidates

execute if score #matches sb.pa matches 2.. run return run title @s actionbar {"text":"This gate fits more than one pen - separate the builds","color":"yellow"}
execute if score #matches sb.pa matches 1 unless score #camp sb.camp matches 1 run return run title @s actionbar {"text":"Restore the Abandoned Camp before keeping animals","color":"yellow"}
execute if score #matches sb.pa matches 1 run return run function skyblock:pasture/generated/activate
execute if score #occupied sb.pa matches 1 run return run title @s actionbar {"text":"This floor already belongs to an active pasture","color":"yellow"}

# Stay quiet for gates that are clearly not part of a pen.
execute if score #best_miss sb.pa matches ..30 run function skyblock:pasture/generated/diagnose
