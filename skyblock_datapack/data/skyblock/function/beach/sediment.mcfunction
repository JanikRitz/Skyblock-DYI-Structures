execute store result score #r sb.be run random value 1..2
execute if score #r sb.be matches 1 run setblock ~ ~ ~ minecraft:gravel
execute if score #r sb.be matches 2 run setblock ~ ~ ~ minecraft:clay
