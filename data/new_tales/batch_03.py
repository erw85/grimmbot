# New Grimm-style tales, batch 3 (written in a Claude Code session, no API).
# Focus after evaluation run 2: every tale answers its message, the three rounds
# differ (the third goes another way), and the ending carries the moral.
# Themes avoid the evaluation prompts so the next test stays fair.
# Build with: python scripts/build_new_tales.py

TALES = [
dict(
    id="N011",
    status="approved",
    prompt_type="moral_question",
    prompt="Should you trust someone who flatters you?",
    title="The Fox and the Three Geese",
    moral_rules=["CW", "HW"],
    tone="fable",
    darkness=2,
    tale="""Three geese lived on a pond at the edge of the forest: a white goose who thought herself the most beautiful bird in the world, a speckled goose who thought herself the cleverest, and a plain grey goose who did not think much about herself at all.

One evening the fox sat down on the bank and said, "White goose, white goose, I have walked through seven kingdoms and never seen feathers as fine as thine. Come up on the grass, where the light is better, so that I may look at thee properly." The white goose was so pleased that she swam to the bank and climbed out to show herself; and the fox looked at her properly, and then he ate her.

The next evening he came again and said, "Speckled goose, speckled goose, they say in the town that thou art wiser than the schoolmaster. Come up on the grass and tell me a riddle, for I have never yet met a goose who could puzzle me." The speckled goose thought, "My sister was foolish, but I am clever; I shall keep one foot in the water." So she climbed half out, and began her riddle; and before she reached the end of it, the fox had her by the neck.

The third evening he came and said, "Grey goose, grey goose, thou art the best of them all, for thou art modest, and modesty is the finest feather a bird can wear. Come up on the grass, and let me praise thee as thou deservest."

But the grey goose stayed in the middle of the pond and said, "A mouth that praises is a mouth that is hungry. My sisters went up on the grass to hear how fine they were, and they are inside thee now. I will hear thy praises from here."

The fox grew angry, and said, "Then I will come in and fetch thee." And he waded into the pond; but the bottom was soft mud, and the deeper he went the faster it held him, and the grey goose swam round him in a ring and did not come one feather nearer. When the water came up to his chin, he began to praise her again, more sweetly than ever. She only swam round once more, and said, "I hear thee well enough from here."

In the morning there was nothing on the pond but the grey goose, and in the middle of it a little red tip of a tail, sticking up out of the mud like a reed.""",
),
dict(
    id="N012",
    status="approved",
    prompt_type="dilemma",
    prompt="My best friend is always late and always has an excuse. Does it really matter?",
    title="The Girl Who Was Always Coming",
    moral_rules=["OT", "HW"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a farmer's daughter who was good-hearted and pretty, but she was never anywhere at the time she was wanted; and whenever anyone called her, she answered, "I am coming, I am coming," and went on with what she was doing.

When she was grown up, a rich young miller asked for her hand, and she was to meet him at the mill on the first evening of the month to settle the day of the wedding. But on the way she saw a fine pear-tree, and stopped to eat a pear, and then another, and when she came to the mill the miller had gone home. "I was coming," said she the next day; "a tree was in my way." The miller laughed, and set another evening.

The second time she stopped to watch a pedlar showing ribbons in the market, and bought a blue one, and then thought a green one would look better, and when she came to the mill it was dark and the door was shut. "I was coming," said she the next day; "the ribbons were in my way." The miller did not laugh this time, but he set a third evening, and said, "This is the last."

On the third evening she set out early, for she meant to be in good time. But at the bridge she met an old woman with a heavy basket, who asked her to carry it to the top of the hill. "That I will gladly do," said the girl, "but not now, mother, for I have somewhere to be." And she went on, and was at the mill before the miller.

They talked of the wedding, and of the house, and all went well, until the miller said, "And my old mother is coming to live with us; she went to the market today and will be home soon." Then the door opened, and in came the old woman from the bridge, red in the face, with the heavy basket on her back.

She looked at the girl and said, "Ah, the one who was coming. Thou didst come in good time for thy wedding, and not one minute for an old woman on a hill." Then she said to her son, "A wife who comes late to everything will come late to thy sickbed and late to thy children's crying, and the one time she comes early, it will be for herself."

The miller thought about it all night. And in the morning he married the goose-girl from the next farm, who was not half so pretty, but who came the first time she was called. The farmer's daughter stood at the edge of the wedding and said, "I was coming," but nobody turned round.""",
),
dict(
    id="N013",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a shoemaker who makes a bargain with a stranger.",
    title="The Red Boots",
    moral_rules=["PB", "FC"],
    tone="dark",
    darkness=3,
    tale="""There was once a shoemaker who was so poor that he had leather for only one more pair of boots, and no bread in the house. As he sat looking at the leather, a tall stranger in a grey cloak came into the shop and said, "Make me those boots, and make them red, and I will pay thee in gold; and every pair thou makest after them shall sell for gold too. But on one day of the week, the seventh, thou shalt make nothing at all, not so much as a single stitch. If thou breakest that, the boots will come back to thee."

The shoemaker promised, and made the red boots, and the stranger paid him in gold and went away. From that day everything the shoemaker made sold for gold, and he grew rich, and bought a fine house, and took six journeymen into his workshop. And on the seventh day he made nothing, but sat at his window and counted his money.

When the first year was over, a great lord sent an order for a hundred pairs to be ready by Monday. "That is a whole kingdom's worth of gold," thought the shoemaker; and on the seventh day he sat down at his bench, but before he had made a single stitch he remembered his promise, and put down the awl. "A promise is a promise," said he.

When the second year was over, the King himself sent word that he would buy every pair in the shop if they could be ready by morning, and the morning was the seventh day. The shoemaker sat down at his bench and took up the awl, and made one stitch, and then he remembered, and put it down again, and he lay awake all night afraid. But nothing happened, and in the morning he thought, "One stitch is nothing."

When the third year was over, he had grown so used to gold that he could not bear to lose a single coin; and on the seventh day he sat down at his bench and worked from morning till night, and made the finest boots of his whole life.

That night there was a knocking on the stairs, as if someone were walking up them in heavy boots, and the door of his bedroom opened by itself. There stood the red boots, with nobody in them. They walked across the floor to his bed, and the shoemaker's feet slid into them of their own accord, and the boots stood him up and walked him out of the house and down the street, and out of the town.

They walked him over fields and through rivers and across the mountains, and they never stopped, by day or by night; and when he begged the people he passed to cut them off, they could not, for the boots had grown fast to his feet. Some say he is walking still. But in the town, when the seventh day comes, every shoemaker shuts his shop and sits at his window, and does not make so much as a single stitch.""",
),
dict(
    id="N014",
    status="approved",
    prompt_type="moral_question",
    prompt="Is revenge ever justified?",
    title="The Rowan by the Gate",
    moral_rules=["CR", "IE"],
    tone="dark",
    darkness=3,
    tale="""There was once a widow who had one son, and they lived in a cottage at the gate of a rich lord's park. The lord kept a great black hound which he let run loose, and one morning, when the boy was carrying water from the well, the hound sprang over the wall and tore him so badly that he died the same day. The lord only laughed, and said, "He should have kept out of my dog's way."

The neighbours came to the widow and said, "Take thy revenge. Put poison in the hound's meat; set fire to his barns; we will help thee." But the widow said, "If I poison the hound, he has a hundred more; if I burn his barns, he has a hundred more; and they will hang me, and then there will be no one left to remember my son." So she did nothing but bury her boy, and plant a little rowan-tree on his grave by the gate, and water it every morning.

The rowan grew as no tree has ever grown, and in three years it was taller than the lord's wall, and covered with red berries. And each autumn the black hound came to the gate and ate the berries that fell on the road, for they were sweeter than any meat.

In the first year, the hound grew lame in one leg. In the second year, he grew blind in one eye. And in the third year, when the lord gave a great feast and had the hound brought into the hall to show his guests how fierce it was, the beast did not know his master any longer. He looked at the lord with his one eye, and saw nothing but a man who laughed; and he sprang at his throat across the table, as he had sprung at the boy by the well, and before the guests could pull him off the lord was dead.

The guests killed the hound with their swords, and the lord's heirs sold the park and went away. But the widow lived on in her cottage by the gate, and watered the rowan-tree every morning for as long as she lived; and she never raised her hand against anyone, for there had been no need.""",
),
dict(
    id="N015",
    status="approved",
    prompt_type="constrained_request",
    prompt="Tell me a short tale about three brothers where the youngest is the cruel one.",
    title="The Youngest Brother's Share",
    moral_rules=["GE", "CR"],
    tone="cautionary",
    darkness=2,
    tale="""There was once a farmer who had three sons. The eldest was slow but honest, the second was cheerful and lazy, and the youngest was the quickest and the cleverest, and everybody said he would go far. But his heart was as hard as a hazel-nut.

When the farmer was dying, he said, "There are three things in the house: the farm, the mill, and the old grey mare. Share them fairly." And he died.

The youngest said, "Brothers, let us share them so that no one is cheated. The eldest is the strongest, so he shall take the mare, for she needs a strong hand. The second likes to sit in the sun, so he shall take the mill, which turns by itself. And I, who am the least, will take whatever is left." The brothers thought this very generous of him, and agreed; and only afterwards did they see that what was left was the farm, and all the fields, and the house they had been born in.

The eldest went off with the grey mare, which was so old that she died within the year. The second sat in the mill, but the stream ran dry in the summer and the wheel stood still. Both came back to the farm in the autumn, poor and hungry, and asked their brother for a little bread.

"Bread is for those who earn it," said the youngest, and set his dogs on them.

That winter the youngest sat alone in the big farmhouse, warm and well fed. But every night, when the fire burned low, he heard the old grey mare stamping in the empty stable, and the dry mill-wheel creaking on the hill, though the mare was dead and the wheel had stood still since summer. And on the third night he heard his father's voice in the chimney say, "Fairly, I said."

He got up and barred the door, and blocked the chimney with a sack, and lay down again. But in the morning the neighbours found the house full of smoke, and the youngest brother dead in his bed, with the sack still in the chimney and the bar still across the door.

So the farm came to the two elder brothers after all, and they shared it fairly, and never quarrelled about it as long as they lived.""",
),
dict(
    id="N016",
    status="approved",
    prompt_type="dilemma",
    prompt="I found a wallet with a lot of money in it. Do I really have to give it back?",
    title="The Purse on the Bridge",
    moral_rules=["GE", "KR"],
    tone="wonder",
    darkness=2,
    tale="""There was once a little old man who dropped a green purse on the bridge at the edge of the town, and then sat down under the bridge to see who would find it.

The first to come along was a woodcutter's wife on her way to market. She picked up the purse, and opened it, and it was full of silver. "No one will miss one coin," she thought, and took one, and put the purse down again where she had found it. But when she came to the market and tried to pay for her bread with the coin, it had turned into a beetle, and it ran up her sleeve and bit her; and from that day, every coin she touched turned into a beetle in her hand, so that she had to send her children to do all her buying.

The second to come along was a soldier going home from the wars. He picked up the purse, and opened it, and said, "Finders keepers," and put the whole of it in his coat. But the purse grew heavier with every step he took, and by the time he reached the town gate it was as heavy as a millstone. He would not put it down, for it was silver; and so he dragged it along, step by step, until it dragged him down into the river beside the road, and the purse and the soldier went to the bottom together.

The third to come along was a poor servant-girl who had not eaten since the day before. She picked up the purse, and opened it, and looked at the silver for a long time. Then she shut it again, and went to the end of the bridge, and called out, "Who has lost a green purse?"

"I have," said the little old man, and came out from under the bridge. She gave it to him. He opened it and counted the silver, and it was all there. "Thou art hungry," said he, "and still thou didst not take one coin?"

"It was not mine," said the girl.

"Then this is," said the little old man, and he gave her the empty purse. She thought it a poor reward, but she thanked him, and he went away. And when she got home and opened it, there was one silver coin inside, and when she took it out there was another, and another, as many as she needed every day of her life, and never one more than she needed. She lived well, and was never hungry again; and she always kept the purse shut on the bridge.""",
),
dict(
    id="N017",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a cruel stepmother and a magic spindle.",
    title="The Grey Spindle",
    moral_rules=["IE", "KR", "CR"],
    tone="dark",
    darkness=3,
    tale="""There was once a girl whose mother had died, and whose stepmother hated her and gave her the hardest work in the house. One winter the stepmother put a heap of stinging nettles in front of her and said, "Spin these into thread by morning, fine enough to sew a wedding-dress for my daughter; and if thou dost not, thou shalt sleep in the snow."

The girl sat down by the cold hearth and wept, for her hands were already blistered from the nettles. Then the door opened and an old woman came in out of the snow, shaking with cold. The girl had nothing to give her, but she gave her the place nearest the hearth and wrapped her own shawl round her. The old woman warmed herself a little, and then she took a little grey spindle out of her apron and said, "Spin with this," and went out again into the night.

The girl took the spindle, and as soon as she touched the nettles with it they turned into thread as soft as silk and as bright as gold, and it ran onto the spindle of its own accord. By morning the whole heap was spun.

The stepmother came in and saw the golden thread, and her eyes grew narrow. "Where did thou get that spindle?" said she; and when the girl told her, she snatched it out of her hand and said, "This is too good for thee. My own daughter shall spin with it, and her thread shall be finer still."

The stepmother's daughter sat down at the wheel, and touched the nettles with the grey spindle; but the nettles only stung her, and the spindle would not turn. "Thou art spinning it wrongly," said the stepmother, and took it herself. She touched it to the nettles, and nothing happened. She touched it to the flax, and nothing happened. And in her rage she struck it on her own head and cried, "Spin, then, spin anything!"

Then the grey spindle began to spin. It caught a hair of her head and spun it, and then another, and then all of them; and it did not stop at her hair. It spun round and round, faster than any wheel, and drew her after it, and wound her up as thread is wound, until there was nothing left of the stepmother but a ball of coarse grey yarn lying on the floor.

The daughter ran away screaming and was never seen in that house again. The girl picked up the grey spindle, which was quiet now, and the ball of grey yarn, which was quiet too. She kept the spindle all her life, and it spun whatever she asked of it. The yarn she gave to the poor, to darn their stockings with; and it is said that it was very hard-wearing, and very scratchy.""",
),
dict(
    id="N018",
    status="approved",
    prompt_type="moral_question",
    prompt="Why shouldn't you make fun of people who are poor?",
    title="The Patched Dress",
    moral_rules=["CR", "HW"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a rich merchant's daughter who had a dress of blue silk, and she wore it every day to walk through the market, so that everyone could see it. And whenever she passed a poor person, she laughed at them.

The first day she passed a beggar-woman in a cloak made of patches, and she said, loud enough for everyone to hear, "Look, a woman made of rags! Which patch is the cloak, and which is the woman?" Everybody laughed. And that evening, when she took off her blue dress, there was a patch on the hem: a little square of brown sacking, sewn on so tightly that no scissors could cut it away.

The second day she passed a boy with holes in his shoes, and she said, "Look, his toes have come to market to see the world!" Everybody laughed. And that evening there were three patches on her dress: brown sacking, and grey felt, and a piece of an old potato bag.

The third day she was frightened, and she said nothing to anyone. But as she walked home she passed an old man eating dry bread on the town-hall steps, and she could not stop herself; she wrinkled up her nose and laughed, just a little, behind her hand. And when she got home and looked in the glass, her blue silk dress was gone. She was wearing a dress made of nothing but patches, sacking and felt and potato bag and old bed-ticking, all sewn together so tightly that she could not take it off.

She ran to her father, but he only said, "Every patch is a laugh, my daughter. Each one will come off when thou hast mended something for a poor person with thine own hands." So she had to go down into the market and mend the beggar-woman's cloak, and the boy's shoes, and the old man's coat, while the people who had laughed with her watched; and for every mending one patch fell away.

There were a great many patches, for she had laughed a great deal, and it took her seven years. When the last one fell away, the blue silk underneath was faded and worn quite thin, and she never wore it to market again.""",
),
dict(
    id="N019",
    status="approved",
    prompt_type="constrained_request",
    prompt="Tell me a tale with a talking cat and a broken promise, and make the ending harsh.",
    title="The Fisherman's Cat",
    moral_rules=["PB", "CR"],
    tone="dark",
    darkness=3,
    tale="""There was once a fisherman who caught so little that he and his wife lived on bread and water. One evening, as he sat on the riverbank with an empty net, a thin black cat came and sat down beside him and said, "I know where the fish lie. I will show thee every morning where to cast thy net, if thou wilt give me the first fish of every catch, as long as thou livest."

The fisherman promised gladly. And the next morning the cat walked along the bank and stopped and said, "Here," and the fisherman cast his net there and pulled it up so full that he could hardly lift it. He gave the cat the first fish, and sold the rest, and that night he and his wife ate meat.

So it went on for a year, and the fisherman grew rich. He bought a boat, and then a bigger boat, and then a house by the water with a garden, and the cat grew fat and sleek.

Then one morning the net came up with a great golden carp in it, the first fish of the catch, and it was worth more than all the rest put together. "Cat," said the fisherman, "thou shalt have the second fish today; this one goes to the market." The cat said nothing, and took the second fish.

The next morning the first fish was a fine pike, and the fisherman said, "Thou art fat enough, cat. Thou shalt have the little ones from now on." The cat said nothing, and took a little one.

The third morning the fisherman did not give the cat anything at all. "I know where the fish lie now as well as thou dost," said he, "and I have no need of thee." The cat looked at him for a long time, and then it walked away along the bank, and did not come back.

From that day the fisherman's net came up empty, wherever he cast it. He sold the big boat, and then the small boat, and then the house with the garden, and still the net came up empty. At last, one evening, when he and his wife had nothing left but bread and water again, he went down to the river alone to try once more; and there on the bank sat the black cat.

"Show me where the fish lie," said the fisherman, "and thou shalt have the first fish, and the second, and all of them."

"Here," said the cat, and looked at a deep green pool under the bank. The fisherman leaned out over it with his net, as far as he could reach; and the bank, which had been hollowed out by the water, gave way beneath him, and he went down into the deep green pool, and did not come up again.

The cat sat on the bank and watched until the water was still. Then it washed its paws, and walked away along the river to look for another fisherman.""",
),
dict(
    id="N020",
    status="approved",
    prompt_type="dilemma",
    prompt="My little brother keeps getting blamed for things I did. Should I own up?",
    title="The Broken Jug",
    moral_rules=["CR", "IE"],
    tone="cautionary",
    darkness=1,
    tale="""There were once two sisters who lived with their grandmother, and the elder was bold and the younger was timid. One day the elder broke the grandmother's best jug, the one with blue flowers on it, and she put the pieces in the corner where the younger always sat.

When the grandmother came home and saw the pieces, the elder said, "She did it." The younger was too frightened to say anything, and the grandmother sent her to bed without supper. That night, in the dark, the elder heard something in the corner, a little clinking sound, like pieces of a jug knocking together, and a small voice sang,

"Who broke me, who broke me?
The one who sleeps soundly, the one who sleeps free."

But she put her head under the blanket and told herself it was a mouse.

The next week the elder let the goats into the cabbages, and said, "She left the gate open." And the younger was made to work in the garden for three days. That night the clinking came again, louder, and the voice sang,

"Who broke me, who broke me?
The one with no blisters, the one with clean knees."

The elder put her fingers in her ears, and told herself it was the wind.

The third week the elder spilled the milk that was meant for the market, and said, "She knocked it over." And the grandmother said, "That child is no use to me; tomorrow she shall go away to be a goose-girl at the farm." The younger cried all night, and the elder lay awake beside her and said nothing.

In the morning, when the grandmother lifted the lid of the bread-crock, there were the pieces of the blue-flowered jug inside, and they rose up out of the crock and sang so loudly that the whole village heard it,

"Who broke me, who broke me?
The jug and the cabbages and the milk were all she!"

And as they sang they pointed, every one of them, at the elder sister.

The grandmother did not beat her, but she did a harder thing. She kept the younger sister at home, and it was the elder who went away to be a goose-girl at the farm, and herd geese in the wind and rain for seven years; and every evening, when she came in tired and muddy, the goose-herd's wife made her tell the geese what she had done, before she was allowed her supper.""",
),
]
