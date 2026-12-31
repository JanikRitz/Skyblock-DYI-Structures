# A beach at the wrong height has to be rebuilt, so there is nothing to wait for.
execute if score #quiet sb.pv matches 1 run return 0
title @s actionbar {"text":"Too high or too low for the sea - see chat","color":"yellow"}
tellraw @s {"text":"Fish cannot live at this height. Build the beach with its water surface between y=51 and y=64.","color":"yellow"}
