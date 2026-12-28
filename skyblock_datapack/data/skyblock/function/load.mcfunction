scoreboard objectives add sb.ms dummy
scoreboard objectives add sb.camp dummy

execute if score #global spawn matches 1 positioned 1 62 -1 unless entity @e[type=minecraft:marker,tag=sb.camp,distance=..1.1] run summon minecraft:marker ~ ~ ~ {Tags:["sb.camp"]}

schedule function skyblock:mineshaft/scan 20t replace
schedule function skyblock:mineshaft/grow 400t replace
schedule function skyblock:camp/restock 6000t replace
