# Ranges of the local coordinates for the macros, from the size stored on the marker.
execute store result storage skyblock:beach left int 1 run scoreboard players get @s sb.be.left
execute store result storage skyblock:beach right int -1 run scoreboard players get @s sb.be.right
execute store result storage skyblock:beach far int 1 run scoreboard players get @s sb.be.far
scoreboard players set #seabed_up sb.be -2
scoreboard players operation #seabed_up sb.be -= @s sb.be.depth
execute store result storage skyblock:beach seabed int 1 run scoreboard players get #seabed_up sb.be
scoreboard players set #back sb.be -1
scoreboard players operation #back sb.be -= @s sb.be.rows
execute store result storage skyblock:beach back int 1 run scoreboard players get #back sb.be

# Every 30 cells of shore or seabed add one more step per wave.
scoreboard players set #30 sb.be 30
scoreboard players set #shore_steps sb.be 1
scoreboard players operation #shore_steps sb.be += @s sb.be.left
scoreboard players operation #shore_steps sb.be += @s sb.be.right
scoreboard players operation #seabed_steps sb.be = #shore_steps sb.be
scoreboard players operation #shore_steps sb.be *= @s sb.be.rows
scoreboard players operation #shore_steps sb.be /= #30 sb.be
scoreboard players set #length sb.be 2
scoreboard players operation #length sb.be += @s sb.be.far
scoreboard players operation #seabed_steps sb.be *= #length sb.be
scoreboard players operation #seabed_steps sb.be /= #30 sb.be
