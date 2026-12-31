scoreboard objectives add sb.ms dummy
scoreboard objectives add sb.camp dummy
scoreboard objectives add sb.pa dummy
scoreboard objectives add sb.vi dummy
function skyblock:pasture/generated/init
schedule function skyblock:pasture/tick 100t replace
schedule function skyblock:village/tick 100t replace

execute if score #global spawn matches 1 positioned 1 62 -1 unless entity @e[type=minecraft:marker,tag=sb.camp,distance=..2] run summon minecraft:marker ~ ~ ~ {Tags:["sb.camp"]}

schedule function skyblock:mineshaft/scan 20t replace
schedule function skyblock:mineshaft/grow 400t replace
schedule function skyblock:camp/restock 6000t replace
