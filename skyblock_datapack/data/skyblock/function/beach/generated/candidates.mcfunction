scoreboard players set #dock sb.be 0
execute rotated 180 0 run function skyblock:beach/generated/dock_left
execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be 0
scoreboard players operation #best sb.be < #dock sb.be
scoreboard players set #dock sb.be 0
execute rotated 180 0 run function skyblock:beach/generated/dock_right
execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be 1
scoreboard players operation #best sb.be < #dock sb.be
scoreboard players set #dock sb.be 0
execute rotated -90 0 run function skyblock:beach/generated/dock_left
execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be 2
scoreboard players operation #best sb.be < #dock sb.be
scoreboard players set #dock sb.be 0
execute rotated -90 0 run function skyblock:beach/generated/dock_right
execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be 3
scoreboard players operation #best sb.be < #dock sb.be
scoreboard players set #dock sb.be 0
execute rotated 0 0 run function skyblock:beach/generated/dock_left
execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be 4
scoreboard players operation #best sb.be < #dock sb.be
scoreboard players set #dock sb.be 0
execute rotated 0 0 run function skyblock:beach/generated/dock_right
execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be 5
scoreboard players operation #best sb.be < #dock sb.be
scoreboard players set #dock sb.be 0
execute rotated 90 0 run function skyblock:beach/generated/dock_left
execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be 6
scoreboard players operation #best sb.be < #dock sb.be
scoreboard players set #dock sb.be 0
execute rotated 90 0 run function skyblock:beach/generated/dock_right
execute if score #dock sb.be < #best sb.be run scoreboard players set #best_id sb.be 7
scoreboard players operation #best sb.be < #dock sb.be
