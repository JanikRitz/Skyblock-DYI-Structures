function skyblock:village/generated/found
scoreboard players set #founded sb.vi 1
function skyblock:village/sync

playsound minecraft:block.bell.use block @a[distance=..24] ~ ~ ~ 2 1
playsound minecraft:block.beacon.activate block @a[distance=..24] ~ ~ ~ 1 1.4
title @a[distance=..24] subtitle {"text":"Two villagers moved in and brought a bell","color":"green"}
title @a[distance=..24] title {"text":"Village Founded","color":"gold"}
