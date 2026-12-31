# The anchor block is the structure's state: no anchor, no site.
execute unless block ~ ~ ~ minecraft:barrel run return run kill @s
execute unless entity @s[tag=sb.be.sized] run return run function skyblock:beach/migrate

scoreboard players operation #left sb.be = @s sb.be.left
scoreboard players operation #right sb.be = @s sb.be.right
scoreboard players operation #far sb.be = @s sb.be.far
scoreboard players operation #depth sb.be = @s sb.be.depth
function skyblock:beach/generated/keep
execute if score #keep sb.be matches 1.. if entity @s[tag=sb.be.on] run return run function skyblock:beach/pause
execute if score #keep sb.be matches 1.. run return 0
execute unless entity @s[tag=sb.be.on] run function skyblock:beach/resume

# Pulses come every 5 seconds; every 6th is a wave.
scoreboard players add @s sb.be 1
execute if score @s sb.be matches 6.. run function skyblock:beach/wave
