function skyblock:village/generated/hints
function skyblock:preview/keep {site:"village"}
execute if score #quiet sb.pv matches 1 run return run function skyblock:village/remaining

title @s actionbar {"text":"House not ready - see chat","color":"yellow"}
playsound minecraft:block.note_block.bass block @s ~ ~ ~ 1 0.8
tellraw @s {"text":"House not ready. Missing blocks stay marked until it is finished or the door is broken:","color":"yellow"}
execute if score #floor sb.vi matches 1.. run tellraw @s [{"text":" - Cobblestone or planks missing in the floor: ","color":"gray"},{"score":{"name":"#floor","objective":"sb.vi"}}]
execute if score #frame sb.vi matches 1.. run tellraw @s [{"text":" - Logs missing in the four corner posts: ","color":"gray"},{"score":{"name":"#frame","objective":"sb.vi"}}]
execute if score #wall sb.vi matches 1.. run tellraw @s [{"text":" - Cobblestone, planks or logs missing in the walls: ","color":"gray"},{"score":{"name":"#wall","objective":"sb.vi"}}]
execute if score #window sb.vi matches 1.. run tellraw @s [{"text":" - Windows missing (glass panes or wooden fences): ","color":"gray"},{"score":{"name":"#window","objective":"sb.vi"}}]
execute if score #roof sb.vi matches 1.. run tellraw @s [{"text":" - Wooden stairs, slabs or planks missing in the roof: ","color":"gray"},{"score":{"name":"#roof","objective":"sb.vi"}}]
execute if score #bed_miss sb.vi matches 1.. run tellraw @s {"text":" - Two beds inside the house","color":"gray"}
execute if score #chest_miss sb.vi matches 1.. run tellraw @s {"text":" - One single chest inside the house, with nine free slots for the first house","color":"gray"}
execute if score #light_miss sb.vi matches 1.. run tellraw @s {"text":" - A torch or lantern inside the house","color":"gray"}
execute if score #clear sb.vi matches 1.. run tellraw @s [{"text":" - Keep the two blocks behind the door free, blocks in the way: ","color":"gray"},{"score":{"name":"#clear","objective":"sb.vi"}}]
execute if score #path sb.vi matches 1.. run tellraw @s [{"text":" - Path and meeting place blocks missing (cobblestone, gravel, planks or path): ","color":"gray"},{"score":{"name":"#path","objective":"sb.vi"}}]
execute if score #farmland sb.vi matches 1.. run tellraw @s [{"text":" - Farmland missing around the water: ","color":"gray"},{"score":{"name":"#farmland","objective":"sb.vi"}}]
execute if score #water sb.vi matches 1.. run tellraw @s {"text":" - A water source in the middle of the farm plot","color":"gray"}
execute if score #composter sb.vi matches 1.. run tellraw @s {"text":" - A composter on the farm plot corner next to the house and path","color":"gray"}
execute if score #base sb.vi matches 1.. run tellraw @s [{"text":" - Solid blocks missing under the water, composter or bell: ","color":"gray"},{"score":{"name":"#base","objective":"sb.vi"}}]
execute if score #bell sb.vi matches 1.. run tellraw @s {"text":" - Keep the space on top of the bell stand free","color":"gray"}
