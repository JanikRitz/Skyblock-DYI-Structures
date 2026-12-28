execute unless entity @s[tag=sb.camp.bound] run function skyblock:camp/bind_chest
execute if entity @s[tag=sb.camp.bound] as @e[type=minecraft:marker,tag=sb.camp.chest,distance=..3,sort=nearest,limit=1] at @s if block ~ ~ ~ minecraft:chest[type=single] run loot insert ~ ~ ~ loot skyblock:abandoned_camp_supplies
