execute store success score #summoned sb.pa run summon minecraft:donkey ~ ~ ~
execute if score #summoned sb.pa matches 1 run scoreboard players remove #left_donkey sb.pa 1
