$execute store result storage skyblock:beach cell.x int 1 run random value $(right)..$(left)
$execute store result storage skyblock:beach cell.z int 1 run random value $(back)..-2
data modify storage skyblock:beach cell.y set value -2
data modify storage skyblock:beach cell.kind set value "shore"
function skyblock:beach/cell with storage skyblock:beach cell

scoreboard players remove #shore_steps sb.be 1
execute if score #shore_steps sb.be matches 0.. run function skyblock:beach/wave_shore with storage skyblock:beach
