# Run by a player at the centre of a loom: once when it is placed, then by its preview.
execute if score #quiet sb.pv matches 0 run function skyblock:preview/stop
kill @e[type=minecraft:marker,tag=sb.ru,distance=..0.5]
scoreboard players set #best sb.ru 999
scoreboard players set #best_id sb.ru -1
function skyblock:ruins/generated/candidates

execute if score #best sb.ru matches 0 unless score #done sb.ms matches 1 run return run function skyblock:preview/wait {site:"ruins",text:"Activate a Mineshaft before digging for ruins"}
execute if score #best sb.ru matches 0 unless score #founded sb.be matches 1 run return run function skyblock:preview/wait {site:"ruins",text:"Finish a Beach before digging for ruins"}
execute if score #best sb.ru matches 0 run return run function skyblock:ruins/activate

# Stay quiet for ordinary looms: most of the gravel around this one must exist.
function skyblock:ruins/generated/check
execute if score #dig_rare sb.ru matches ..2 run function skyblock:ruins/report
