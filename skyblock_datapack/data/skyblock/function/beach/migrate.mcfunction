# Beaches from before the variable size: 5 wide, 3 long, 3 deep, one direction per tag.
execute if entity @s[tag=sb.be.r0] run tp @s ~ ~ ~ 180 0
execute if entity @s[tag=sb.be.r1] run tp @s ~ ~ ~ -90 0
execute if entity @s[tag=sb.be.r2] run tp @s ~ ~ ~ 0 0
execute if entity @s[tag=sb.be.r3] run tp @s ~ ~ ~ 90 0
scoreboard players set @s sb.be.left 0
scoreboard players set @s sb.be.right 4
scoreboard players set @s sb.be.far 1
scoreboard players set @s sb.be.depth 3
scoreboard players set @s sb.be.rows 3
tag @s add sb.be.left
tag @s add sb.be.sized
