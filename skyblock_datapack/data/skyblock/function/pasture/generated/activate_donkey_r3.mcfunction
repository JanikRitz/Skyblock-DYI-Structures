summon minecraft:marker ~ ~ ~ {Tags:["sb.pa.pen","sb.pa.donkey","sb.pa.r3"]}
function skyblock:pasture/generated/floor_r3
scoreboard players set #new sb.pa 0
execute if score #donkey sb.pa matches 0 run scoreboard players set #new sb.pa 1
execute if score #new sb.pa matches 1 run function skyblock:pasture/generated/claim_donkey
execute if score #donkey sb.pa matches 1 run function skyblock:pasture/generated/spawn_donkey_r3
playsound minecraft:block.beacon.activate block @a[distance=..24] ~ ~ ~ 1 1.4
particle minecraft:happy_villager ~0.5 ~1.5 ~1.5 0.8 0.6 1.6 0 40
execute if score #new sb.pa matches 1 run title @a[distance=..24] subtitle {"text":"A breeding pair of donkeys has arrived","color":"green"}
execute if score #new sb.pa matches 0 run title @a[distance=..24] subtitle {"text":"Pen restored - its first pair was already awarded","color":"yellow"}
execute if score #donkey sb.pa matches 1 run title @a[distance=..24] subtitle {"text":"Clear the pen so the donkeys can arrive","color":"yellow"}
title @a[distance=..24] title {"text":"Donkey Pasture","color":"gold"}
function skyblock:pasture/sync
