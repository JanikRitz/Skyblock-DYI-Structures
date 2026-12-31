execute store success score #summoned sb.pa run summon minecraft:sheep ~ ~ ~
execute if score #summoned sb.pa matches 1 run scoreboard players remove #left_sheep sb.pa 1
