function skyblock:beach/generated/hints
function skyblock:preview/keep {site:"beach"}
execute if score #quiet sb.pv matches 1 if score #miss sb.be matches 1 if score #small sb.be matches 1 run return run title @s actionbar [{"text":"Beach: needs more deep water, ","color":"yellow"},{"score":{"name":"#deep","objective":"sb.be"}},{"text":" of 15 blocks"}]
execute if score #quiet sb.pv matches 1 run return run title @s actionbar [{"text":"Beach: ","color":"yellow"},{"score":{"name":"#miss","objective":"sb.be"}},{"text":" blocks to go"}]

title @s actionbar {"text":"Beach not ready - see chat","color":"yellow"}
playsound minecraft:block.note_block.bass block @s ~ ~ ~ 1 0.8
tellraw @s {"text":"Beach not ready. Missing blocks stay marked until it is finished or the barrel is broken:","color":"yellow"}
execute unless predicate skyblock:beach_height run tellraw @s {"text":" - Wrong height: the water surface must be between y=51 and y=64","color":"red"}
execute if score #size sb.be matches 1 run tellraw @s {"text":" - Too large: at most 14 wide, 6 out to sea and 5 deep","color":"red"}
execute if score #small sb.be matches 1 run tellraw @s [{"text":" - Too small: at least 15 blocks of water must be as deep as below the dock, now ","color":"red"},{"score":{"name":"#deep","objective":"sb.be"}}]
scoreboard players set #length sb.be 2
scoreboard players operation #length sb.be += #far sb.be
tellraw @s [{"text":" - Planned size: ","color":"gray"},{"score":{"name":"#width","objective":"sb.be"}},{"text":" wide (5-14), "},{"score":{"name":"#length","objective":"sb.be"}},{"text":" out to sea (3-6), "},{"score":{"name":"#depth","objective":"sb.be"}},{"text":" deep (3-5), shore "},{"score":{"name":"#rows","objective":"sb.be"}},{"text":" (3-6)"}]
function skyblock:beach/generated/report
