scoreboard players set #floor sb.vi 0
scoreboard players set #frame sb.vi 0
scoreboard players set #wall sb.vi 0
scoreboard players set #window sb.vi 0
scoreboard players set #roof sb.vi 0
scoreboard players set #path sb.vi 0
scoreboard players set #farmland sb.vi 0
scoreboard players set #water sb.vi 0
scoreboard players set #composter sb.vi 0
scoreboard players set #base sb.vi 0
scoreboard players set #clear sb.vi 0
scoreboard players set #bell sb.vi 0
execute unless block ~2 ~-1 ~3 minecraft:farmland run scoreboard players add #farmland sb.vi 1
execute unless block ~3 ~-1 ~3 minecraft:farmland run scoreboard players add #farmland sb.vi 1
execute unless block ~4 ~-1 ~3 minecraft:farmland run scoreboard players add #farmland sb.vi 1
execute unless block ~-5 ~3 ~3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~3 ~3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~3 ~3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~3 ~3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~3 ~3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~3 ~3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~1 ~3 ~3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~3 ~-2 ~2 #skyblock:village_wall run scoreboard players add #base sb.vi 1
execute unless block ~-4 ~-1 ~2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-3 ~-1 ~2 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-2 ~-1 ~2 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-1 ~-1 ~2 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~ ~-1 ~2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~2 ~-1 ~2 minecraft:farmland run scoreboard players add #farmland sb.vi 1
execute unless block ~3 ~-1 ~2 minecraft:water[level=0] run scoreboard players add #water sb.vi 1
execute unless block ~4 ~-1 ~2 minecraft:farmland run scoreboard players add #farmland sb.vi 1
execute unless block ~-4 ~ ~2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-3 ~ ~2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-2 ~ ~2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-1 ~ ~2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~ ~2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-4 ~1 ~2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-3 ~1 ~2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-2 ~1 ~2 #skyblock:village_window run scoreboard players add #window sb.vi 1
execute unless block ~-1 ~1 ~2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~1 ~2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-4 ~2 ~2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-3 ~2 ~2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-2 ~2 ~2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-1 ~2 ~2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~2 ~2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-5 ~3 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~3 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~3 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~3 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~3 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~3 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~1 ~3 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~4 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~4 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~4 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~4 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~4 ~2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~-1 ~1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-3 ~-1 ~1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-2 ~-1 ~1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-1 ~-1 ~1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~ ~-1 ~1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~2 ~-1 ~1 #skyblock:village_wall run scoreboard players add #base sb.vi 1
execute unless block ~3 ~-1 ~1 minecraft:farmland run scoreboard players add #farmland sb.vi 1
execute unless block ~4 ~-1 ~1 minecraft:farmland run scoreboard players add #farmland sb.vi 1
execute unless block ~-4 ~ ~1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~ ~1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~2 ~ ~1 minecraft:composter run scoreboard players add #composter sb.vi 1
execute unless block ~-4 ~1 ~1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~1 ~1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-4 ~2 ~1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~2 ~1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-5 ~3 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~3 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~3 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~1 ~3 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~4 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~4 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~4 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~4 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~4 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~5 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~5 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~5 ~1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~-1 ~ #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-3 ~-1 ~ #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-2 ~-1 ~ #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-1 ~-1 ~ #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~ ~-1 ~ #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~1 ~-1 ~ #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~2 ~-1 ~ #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~3 ~-1 ~ #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~4 ~-1 ~ #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~-4 ~ ~ #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-4 ~1 ~ #skyblock:village_window run scoreboard players add #window sb.vi 1
execute unless block ~-4 ~2 ~ #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~2 ~ #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-5 ~3 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~3 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~3 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~1 ~3 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~4 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~4 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~4 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~4 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~5 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~5 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~5 ~ #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~-1 ~-1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-3 ~-1 ~-1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-2 ~-1 ~-1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-1 ~-1 ~-1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~ ~-1 ~-1 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~2 ~-1 ~-1 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~3 ~-1 ~-1 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~4 ~-1 ~-1 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~-4 ~ ~-1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~ ~-1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-4 ~1 ~-1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~1 ~-1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-4 ~2 ~-1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~2 ~-1 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-5 ~3 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~3 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~3 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~1 ~3 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~4 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~4 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~4 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~4 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~4 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~5 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~5 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~5 ~-1 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~-1 ~-2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-3 ~-1 ~-2 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-2 ~-1 ~-2 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~-1 ~-1 ~-2 #skyblock:village_wall run scoreboard players add #floor sb.vi 1
execute unless block ~ ~-1 ~-2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~2 ~-1 ~-2 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~3 ~-1 ~-2 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~4 ~-1 ~-2 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~-4 ~ ~-2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-3 ~ ~-2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-2 ~ ~-2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-1 ~ ~-2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~ ~-2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~3 ~ ~-2 #skyblock:village_wall run scoreboard players add #base sb.vi 1
execute unless block ~-4 ~1 ~-2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-3 ~1 ~-2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-2 ~1 ~-2 #skyblock:village_window run scoreboard players add #window sb.vi 1
execute unless block ~-1 ~1 ~-2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~1 ~-2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-4 ~2 ~-2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-3 ~2 ~-2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-2 ~2 ~-2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~-1 ~2 ~-2 #skyblock:village_wall run scoreboard players add #wall sb.vi 1
execute unless block ~ ~2 ~-2 #minecraft:logs run scoreboard players add #frame sb.vi 1
execute unless block ~-5 ~3 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~3 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~3 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~3 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~3 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~3 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~1 ~3 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~4 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~4 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~4 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~4 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~4 ~-2 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~2 ~-1 ~-3 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~3 ~-1 ~-3 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~4 ~-1 ~-3 #skyblock:village_path run scoreboard players add #path sb.vi 1
execute unless block ~-5 ~3 ~-3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-4 ~3 ~-3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-3 ~3 ~-3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~3 ~-3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-1 ~3 ~-3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~ ~3 ~-3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~1 ~3 ~-3 #skyblock:village_roof run scoreboard players add #roof sb.vi 1
execute unless block ~-2 ~ ~ minecraft:air run scoreboard players add #clear sb.vi 1
execute unless block ~-1 ~ ~ minecraft:air run scoreboard players add #clear sb.vi 1
execute unless block ~-2 ~1 ~ minecraft:air run scoreboard players add #clear sb.vi 1
execute unless block ~-1 ~1 ~ minecraft:air run scoreboard players add #clear sb.vi 1
execute unless block ~3 ~1 ~-2 minecraft:air unless block ~3 ~1 ~-2 minecraft:bell run scoreboard players add #bell sb.vi 1
execute positioned ~-2 ~ ~ run function skyblock:village/generated/interior
scoreboard players set #miss sb.vi 0
scoreboard players operation #miss sb.vi += #floor sb.vi
scoreboard players operation #miss sb.vi += #frame sb.vi
scoreboard players operation #miss sb.vi += #wall sb.vi
scoreboard players operation #miss sb.vi += #window sb.vi
scoreboard players operation #miss sb.vi += #roof sb.vi
scoreboard players operation #miss sb.vi += #path sb.vi
scoreboard players operation #miss sb.vi += #farmland sb.vi
scoreboard players operation #miss sb.vi += #water sb.vi
scoreboard players operation #miss sb.vi += #composter sb.vi
scoreboard players operation #miss sb.vi += #base sb.vi
scoreboard players operation #miss sb.vi += #clear sb.vi
scoreboard players operation #miss sb.vi += #bell sb.vi
scoreboard players operation #miss sb.vi += #bed_miss sb.vi
scoreboard players operation #miss sb.vi += #chest_miss sb.vi
scoreboard players operation #miss sb.vi += #light_miss sb.vi
