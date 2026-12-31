scoreboard players operation #to_go sb.pa = #best_miss sb.pa
execute if score #closest sb.pa matches 1.. run scoreboard players operation #to_go sb.pa += #closest_miss sb.pa
execute if score #quiet sb.pv matches 1 if score #to_go sb.pa matches 0 run return run title @s actionbar {"text":"Pasture: needs one animal's porch feature","color":"yellow"}
execute if score #quiet sb.pv matches 1 run return run title @s actionbar [{"text":"Pasture: ","color":"yellow"},{"score":{"name":"#to_go","objective":"sb.pa"}},{"text":" blocks to go"}]

title @s actionbar {"text":"Pasture not ready - see chat","color":"yellow"}
playsound minecraft:block.note_block.bass block @s ~ ~ ~ 1 0.8
tellraw @s {"text":"Pasture not ready. Missing blocks stay marked until it is finished or the gate is broken:","color":"yellow"}
execute if score #floor sb.pa matches 1.. run tellraw @s [{"text":" - Floor: blocks that are not dirt or grass: ","color":"gray"},{"score":{"name":"#floor","objective":"sb.pa"}}]
execute if score #support sb.pa matches 1.. run tellraw @s [{"text":" - Oak planks or cobblestone missing under the fences, porch and trough: ","color":"gray"},{"score":{"name":"#support","objective":"sb.pa"}}]
execute if score #fence sb.pa matches 1.. run tellraw @s [{"text":" - Oak fences missing: ","color":"gray"},{"score":{"name":"#fence","objective":"sb.pa"}}]
execute if score #gate sb.pa matches 1.. run tellraw @s {"text":" - Two closed oak fence gates side by side on one short end","color":"gray"}
execute if score #trough sb.pa matches 1.. run tellraw @s {"text":" - Trough (either long side, middle row): stair open side on the fence, with an upright trapdoor on each side","color":"gray"}
execute if score #water sb.pa matches 1.. run tellraw @s {"text":" - Fill the trough stair with water, keeping the fence behind it dry","color":"gray"}
execute if score #interior sb.pa matches 1.. run tellraw @s [{"text":" - Blocks in the way inside the pen: ","color":"gray"},{"score":{"name":"#interior","objective":"sb.pa"}}]
function skyblock:pasture/generated/report_feature
