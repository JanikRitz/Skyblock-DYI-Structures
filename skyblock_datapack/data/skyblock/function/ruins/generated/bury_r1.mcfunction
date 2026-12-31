# One find in three is rare, and rare finds only appear in the room.
execute store result score #kind sb.ru run random value 1..3
execute if score #kind sb.ru matches 3 run return run function skyblock:ruins/generated/rare_r1
execute store result score #cell sb.ru run random value 0..18
execute if score #cell sb.ru matches 0 positioned ~1 ~ ~-1 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 1 positioned ~ ~ ~-1 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 2 positioned ~-1 ~ ~-1 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 3 positioned ~1 ~ ~ run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 4 positioned ~-1 ~ ~ run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 5 positioned ~1 ~ ~1 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 6 positioned ~ ~ ~1 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 7 positioned ~-1 ~ ~1 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 8 positioned ~-4 ~ ~-5 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 9 positioned ~1 ~2 ~-5 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 10 positioned ~ ~2 ~-5 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 11 positioned ~-1 ~2 ~-5 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 12 positioned ~1 ~2 ~-4 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 13 positioned ~ ~2 ~-4 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 14 positioned ~-1 ~2 ~-4 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 15 positioned ~1 ~2 ~-3 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 16 positioned ~ ~2 ~-3 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 17 positioned ~-1 ~2 ~-3 run return run function skyblock:ruins/bury_common
execute if score #cell sb.ru matches 18 positioned ~-5 ~ ~1 run return run function skyblock:ruins/bury_common
