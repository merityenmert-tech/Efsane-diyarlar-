import c1,c2,c3,c4; from forge import pack
N=[c1.wolf,c1.dragon,c1.golem]+[getattr(c2,n) for n in 'hound fox boar bear ram lizard bull turtle ogre orc yeti minotaur demon treant'.split()]+[getattr(c3,n) for n in 'bat bird wyvern imp bee spider scorpion crab serpent naga worm slime shroom plant ghost spirit'.split()]
N+=[getattr(c4,n) for n in 'skel zombie mummy pharaoh knight seraph rogue archer lich witch cultist dwarf chief'.split()]
pack([f() for f in N],'beasts.bin')
