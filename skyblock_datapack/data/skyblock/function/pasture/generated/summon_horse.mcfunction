execute store success score #summoned sb.pa run summon minecraft:horse ~ ~ ~
execute if score #summoned sb.pa matches 1 run scoreboard players remove #left_horse sb.pa 1
