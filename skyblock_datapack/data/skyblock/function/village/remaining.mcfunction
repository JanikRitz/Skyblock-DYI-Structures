# Furniture has no fixed place and no marker, so name it once nothing else is missing.
scoreboard players operation #layout sb.vi = #miss sb.vi
scoreboard players operation #layout sb.vi -= #bed_miss sb.vi
scoreboard players operation #layout sb.vi -= #chest_miss sb.vi
scoreboard players operation #layout sb.vi -= #light_miss sb.vi
execute if score #layout sb.vi matches 1.. run return run title @s actionbar [{"text":"House: ","color":"yellow"},{"score":{"name":"#miss","objective":"sb.vi"}},{"text":" blocks to go"}]
execute if score #bed_miss sb.vi matches 1 run return run title @s actionbar {"text":"House: needs two beds inside","color":"yellow"}
execute if score #chest_miss sb.vi matches 1 run return run title @s actionbar {"text":"House: needs one single chest inside, with nine free slots","color":"yellow"}
title @s actionbar {"text":"House: needs a torch or lantern inside","color":"yellow"}
