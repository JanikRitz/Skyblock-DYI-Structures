scoreboard players set #size sb.be 1
execute if score #left sb.be matches 14.. run scoreboard players set #left sb.be 13
scoreboard players set #right sb.be 13
scoreboard players operation #right sb.be -= #left sb.be
function skyblock:beach/generated/width
