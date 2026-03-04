# import the api
from mcpi_addons.minecraft import Minecraft
#initialize the api
mc = Minecraft.create()
mc.postToChat("Hello TEC 284")

x = input ("x Coordinate: ");
y = input ("y Coordinate: ");
z = input ("z Coordinate: ");

x = int(x)
y = int(y)
z = int(z)

l = input ("Length: ");
w = input ("Width: ");
h = input ("Height: ");

l = int(l)
w = int(w)
h = int(h)

mc.setBlocks(x,y,z, x + w, y + h, z + l, 57)
mc.setBlock(x + 1,y,z + 1, x + w - 1, y + h - 1, z + l -1 , 0)
