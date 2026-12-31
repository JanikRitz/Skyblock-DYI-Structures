execute store success score #summoned sb.pa run summon minecraft:cow ~ ~ ~
execute if score #summoned sb.pa matches 1 run scoreboard players remove #left_cow sb.pa 1
