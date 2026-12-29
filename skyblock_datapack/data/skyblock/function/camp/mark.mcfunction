execute align xyz positioned ~-1.5 ~-.5 ~-1.5 unless entity @e[type=minecraft:marker,tag=sb.camp,dx=2,dy=0,dz=2,limit=1] run return run title @s actionbar {"text":"Place the campfire within one block of its original campsite position","color":"yellow"}

execute align xyz positioned ~-1.5 ~-.5 ~-1.5 as @e[type=minecraft:marker,tag=sb.camp,dx=2,dy=0,dz=2,limit=1] positioned ~1.5 ~.5 ~1.5 run function skyblock:camp/check
