# Run by a player at the centre of a barrel: once when it is placed, then by its preview.
execute if score #quiet sb.pv matches 0 run function skyblock:preview/stop
kill @e[type=minecraft:marker,tag=sb.be,distance=..0.5]
scoreboard players set #best sb.be 999
scoreboard players set #best_id sb.be -1
function skyblock:beach/generated/candidates

# The dock decides the direction. Stay quiet for barrels that are clearly not on one.
execute if score #best sb.be matches 3.. run return 0
function skyblock:beach/generated/check

execute if score #miss sb.be matches 1.. run return run function skyblock:beach/report
execute unless predicate skyblock:beach_height run return run function skyblock:beach/wrong_height
execute unless score #camp sb.camp matches 1 run return run function skyblock:preview/wait {site:"beach",text:"Restore the Abandoned Camp before building a beach"}
function skyblock:beach/activate
