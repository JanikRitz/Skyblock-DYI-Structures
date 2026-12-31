function skyblock:ruins/generated/hints
function skyblock:preview/keep {site:"ruins"}
execute if score #quiet sb.pv matches 1 run return run title @s actionbar [{"text":"Trail ruins: ","color":"yellow"},{"score":{"name":"#miss","objective":"sb.ru"}},{"text":" blocks to go"}]

title @s actionbar {"text":"Trail ruins not ready - see chat","color":"yellow"}
playsound minecraft:block.note_block.bass block @s ~ ~ ~ 1 0.8
tellraw @s {"text":"Trail ruins not ready. Missing blocks stay marked until they are finished or the loom is broken:","color":"yellow"}
function skyblock:ruins/generated/report
