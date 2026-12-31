scoreboard players set #dock sb.be 0
scoreboard players set #flood sb.be 0
scoreboard players set #keep sb.be 0
function skyblock:beach/generated/dock_right
function skyblock:beach/generated/keep_area
scoreboard players operation #keep sb.be += #dock sb.be
scoreboard players operation #keep sb.be += #flood sb.be
