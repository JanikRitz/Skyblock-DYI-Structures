# Run by the new marker: it remembers the direction and the measured size.
tag @s remove sb.be.new
tp @s ~ ~ ~ ~ ~
scoreboard players operation @s sb.be.left = #left sb.be
scoreboard players operation @s sb.be.right = #right sb.be
scoreboard players operation @s sb.be.far = #far sb.be
scoreboard players operation @s sb.be.depth = #depth sb.be
scoreboard players operation @s sb.be.rows = #rows sb.be
function skyblock:beach/bounds
function skyblock:beach/biome with storage skyblock:beach
