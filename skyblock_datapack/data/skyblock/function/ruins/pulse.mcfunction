# The anchor block is the structure's state: no anchor, no site.
execute unless block ~ ~ ~ minecraft:loom run return run kill @s

function skyblock:ruins/generated/keep
execute if score #keep sb.ru matches ..-1 run return 0
execute if score #keep sb.ru matches 1.. if entity @s[tag=sb.ru.on] run return run function skyblock:ruins/pause
execute if score #keep sb.ru matches 1.. run return 0
execute unless entity @s[tag=sb.ru.on] run function skyblock:ruins/resume

# Pulses come every 5 seconds; every 24th buries a find.
scoreboard players add @s sb.ru 1
execute if score @s sb.ru matches 24.. run function skyblock:ruins/bury
