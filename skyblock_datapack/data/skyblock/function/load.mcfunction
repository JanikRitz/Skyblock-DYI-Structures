scoreboard objectives add sb.ms dummy
scoreboard objectives add sb.camp dummy
scoreboard objectives add sb.pa dummy
scoreboard objectives add sb.vi dummy
scoreboard objectives add sb.be dummy
scoreboard objectives add sb.ru dummy
scoreboard objectives add sb.be.left dummy
scoreboard objectives add sb.be.right dummy
scoreboard objectives add sb.be.far dummy
scoreboard objectives add sb.be.depth dummy
scoreboard objectives add sb.be.rows dummy
scoreboard objectives add sb.pv dummy
scoreboard players set #quiet sb.pv 0
function skyblock:pasture/generated/init
schedule function skyblock:pasture/tick 100t replace
schedule function skyblock:village/tick 100t replace
schedule function skyblock:beach/tick 100t replace
schedule function skyblock:ruins/tick 100t replace
schedule function skyblock:preview/tick 80t replace

execute if score #global spawn matches 1 positioned 1 62 -1 unless entity @e[type=minecraft:marker,tag=sb.camp,distance=..2] run summon minecraft:marker ~ ~ ~ {Tags:["sb.camp"]}

schedule function skyblock:mineshaft/scan 20t replace
schedule function skyblock:mineshaft/grow 800t replace
schedule function skyblock:camp/restock 6000t replace
