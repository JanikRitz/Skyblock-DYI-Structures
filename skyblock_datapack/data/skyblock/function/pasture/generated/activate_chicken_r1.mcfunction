summon minecraft:marker ~ ~ ~ {Tags:["sb.pa.pen","sb.pa.chicken","sb.pa.r1"]}
function skyblock:pasture/generated/floor_r1
scoreboard players set #new sb.pa 0
execute if score #chicken sb.pa matches 0 run scoreboard players set #new sb.pa 1
execute if score #new sb.pa matches 1 run function skyblock:pasture/generated/claim_chicken
execute if score #chicken sb.pa matches 1 run function skyblock:pasture/generated/spawn_chicken_r1
playsound minecraft:block.beacon.activate block @a[distance=..24] ~ ~ ~ 1 1.4
particle minecraft:happy_villager ~0.5 ~1.5 ~1.5 0.8 0.6 1.6 0 40
execute if score #new sb.pa matches 1 run title @a[distance=..24] subtitle {"text":"A breeding pair of chickens has arrived","color":"green"}
execute if score #new sb.pa matches 0 run title @a[distance=..24] subtitle {"text":"Pen restored - its first pair was already awarded","color":"yellow"}
execute if score #chicken sb.pa matches 1 run title @a[distance=..24] subtitle {"text":"Clear the pen so the chickens can arrive","color":"yellow"}
title @a[distance=..24] title {"text":"Chicken Pasture","color":"gold"}
function skyblock:pasture/sync
