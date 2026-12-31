# Keeps the markers of an unfinished build alive; run at its anchor block.
$execute unless entity @e[type=minecraft:marker,tag=sb.pv,distance=..0.5] run summon minecraft:marker ~ ~ ~ {Tags:["sb.pv","sb.pv.$(site)"]}
tag @e[type=minecraft:marker,tag=sb.pv,distance=..0.5] add sb.pv.live
