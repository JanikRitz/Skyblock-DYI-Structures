# Run by a player at the centre of the lower half of a door: once when it is placed, then by its preview.
execute if score #quiet sb.pv matches 0 run function skyblock:preview/stop
scoreboard players set #best sb.vi 999
scoreboard players set #best_id sb.vi -1
function skyblock:village/generated/candidates

execute if score #best sb.vi matches 0 unless score #first sb.pa matches 1 run return run function skyblock:preview/wait {site:"village",text:"Finish an animal pasture before inviting villagers"}
execute if score #best sb.vi matches 0 run return run function skyblock:village/activate

# Stay quiet for doors that are clearly not on a village house: most of its floor must exist.
function skyblock:village/generated/check
execute if score #floor sb.vi matches ..5 run function skyblock:village/report
