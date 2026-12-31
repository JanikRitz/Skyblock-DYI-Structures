# The first house in the world founds the village; its bell, chest loot and unlock are given once.
execute unless score #founded sb.vi matches 1 run return run function skyblock:village/found

# Villagers can breed, so replacing lost ones is no shortcut and keeps the main line completable.
execute unless entity @e[type=minecraft:villager,distance=..48] run return run function skyblock:village/resettle

playsound minecraft:block.note_block.bell block @a[distance=..24] ~ ~ ~ 1 1.2
title @a[distance=..24] actionbar {"text":"House finished - spare beds let your villagers breed","color":"green"}
