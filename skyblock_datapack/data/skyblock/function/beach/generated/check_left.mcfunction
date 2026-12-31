scoreboard players set #dock sb.be 0
scoreboard players set #shore sb.be 0
scoreboard players set #seabed sb.be 0
scoreboard players set #water sb.be 0
scoreboard players set #small sb.be 0
scoreboard players set #deep sb.be 0
function skyblock:beach/generated/measure
function skyblock:beach/generated/dock_left
execute if score #width sb.be matches ..1 run scoreboard players add #right sb.be 1
execute if score #width sb.be matches ..2 run scoreboard players add #right sb.be 1
execute if score #width sb.be matches ..3 run scoreboard players add #right sb.be 1
execute if score #width sb.be matches ..4 run scoreboard players add #right sb.be 1
function skyblock:beach/generated/width
function skyblock:beach/generated/area
execute if score #water sb.be matches 0 unless score #deep sb.be matches 15.. run scoreboard players set #small sb.be 1
scoreboard players set #miss sb.be 0
scoreboard players operation #miss sb.be += #size sb.be
scoreboard players operation #miss sb.be += #dock sb.be
scoreboard players operation #miss sb.be += #shore sb.be
scoreboard players operation #miss sb.be += #seabed sb.be
scoreboard players operation #miss sb.be += #water sb.be
scoreboard players operation #miss sb.be += #small sb.be
