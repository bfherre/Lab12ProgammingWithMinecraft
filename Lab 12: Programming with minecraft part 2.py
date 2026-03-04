#import the API
from mcpi_addons.minecraft import Minecraft

mc = Minecraft.create()
import time

count = 0
while count < 5:
    pos = mc.player.getPos()
    mc.setBlock(pos.x, pos.y - 1, pos.z, 12)
    count += 1
    time.sleep(1)
