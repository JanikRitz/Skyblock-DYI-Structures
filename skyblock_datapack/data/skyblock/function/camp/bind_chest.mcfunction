scoreboard players set #camp_chest sb.camp 0
function skyblock:camp/check_area
execute unless score #camp_chest sb.camp matches 1 run return run title @a[distance=..24] actionbar {"text":"Camp supplies paused: leave exactly one single chest in the 5x5 area to bind it","color":"yellow"}

tag @s add sb.camp.binding
function skyblock:camp/check_area
tag @s remove sb.camp.binding
execute unless entity @s[tag=sb.camp.bound] run title @a[distance=..24] actionbar {"text":"Camp supplies paused: unable to bind a single chest","color":"yellow"}
