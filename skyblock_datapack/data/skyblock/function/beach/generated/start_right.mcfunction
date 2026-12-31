summon minecraft:marker ~ ~ ~ {Tags:["sb.be","sb.be.on","sb.be.sized","sb.be.right","sb.be.new"]}
execute as @e[type=minecraft:marker,tag=sb.be.new,distance=..0.5] run function skyblock:beach/size
