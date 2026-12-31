execute store result score #cell sb.ru run random value 0..7
execute if score #cell sb.ru matches 0 positioned ~1 ~ ~1 run return run function skyblock:ruins/bury_rare
execute if score #cell sb.ru matches 1 positioned ~1 ~ ~ run return run function skyblock:ruins/bury_rare
execute if score #cell sb.ru matches 2 positioned ~1 ~ ~-1 run return run function skyblock:ruins/bury_rare
execute if score #cell sb.ru matches 3 positioned ~ ~ ~1 run return run function skyblock:ruins/bury_rare
execute if score #cell sb.ru matches 4 positioned ~ ~ ~-1 run return run function skyblock:ruins/bury_rare
execute if score #cell sb.ru matches 5 positioned ~-1 ~ ~1 run return run function skyblock:ruins/bury_rare
execute if score #cell sb.ru matches 6 positioned ~-1 ~ ~ run return run function skyblock:ruins/bury_rare
execute if score #cell sb.ru matches 7 positioned ~-1 ~ ~-1 run return run function skyblock:ruins/bury_rare
