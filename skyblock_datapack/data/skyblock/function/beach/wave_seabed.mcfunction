$execute store result storage skyblock:beach cell.x int 1 run random value $(right)..$(left)
$execute store result storage skyblock:beach cell.z int 1 run random value -1..$(far)
$data modify storage skyblock:beach cell.y set value $(seabed)
data modify storage skyblock:beach cell.kind set value "seabed"
function skyblock:beach/cell with storage skyblock:beach cell

scoreboard players remove #seabed_steps sb.be 1
execute if score #seabed_steps sb.be matches 0.. run function skyblock:beach/wave_seabed with storage skyblock:beach
