# New Grimm-style tales, batch 4 (written in a Claude Code session, no API).
# Everyday questions recast as tales; three rounds with a different third; the
# ending carries the moral. Themes avoid the evaluation prompts.
# Build with: python scripts/build_new_tales.py

TALES = [
dict(
    id="N021",
    status="approved",
    prompt_type="moral_question",
    prompt="Is gossip really that harmful?",
    title="The Well That Talked",
    moral_rules=["CR"],
    tone="dark",
    darkness=2,
    tale="""There was once a village with one well in the middle of it, and every morning the women met there to draw water. One of them, a baker's wife, could never draw her bucket without whispering something down the well about somebody else, for she said the well was the only one who never told.

The first morning she whispered, "The tailor's daughter has a new ribbon, and nobody knows who gave it to her." The second morning she whispered, "The shepherd counts more sheep going out than coming home." And the women laughed, and the stories went round the village before the buckets were full.

The third morning she leaned over the well and whispered, "The miller's young wife goes into the forest every night, and I have seen her talking to the crows. She is a witch." That story went round the village faster than any of the others. By evening the people had gathered at the miller's door with sticks and torches, and they drove the young wife out of the village, and set fire to her garden, and she was never seen there again.

But the next morning, when the women let down their buckets, the well spoke. It spoke in the baker's wife's voice, so that everyone could hear: "The tailor's daughter's ribbon came from her grandmother, who saved for it all winter. The shepherd counts badly because he cannot see in the dusk. The miller's wife went into the forest every night to gather herbs for her sick mother, and fed the crows with her own bread, and is no more a witch than a loaf is."

Then the well was silent. The women turned and looked at the baker's wife.

From that day the well spoke every time she came near it, and it said, in her own voice, every word she had ever whispered into it, true or false, and who had been hurt by each one. She could not draw water without the whole village hearing what she had said; and so she stopped going to the well. She had to carry her water two miles from the river, every day, in winter and summer, for the rest of her life.

As for the well, when she was dead it never spoke again. But the women of that village still draw their water in silence, and if one of them begins a story about somebody else, the others look at the well, and she stops.""",
),
dict(
    id="N022",
    status="approved",
    prompt_type="dilemma",
    prompt="My sister copies everything I do and then says it was her idea. What happens to copycats?",
    title="The Same Answers",
    moral_rules=["GE", "CR"],
    tone="wonder",
    darkness=2,
    tale="""There were once two girls in a village, one poor and one rich, and the rich one could never bear the poor one to have anything she had not.

One day the poor girl went to the well, and a little grey man was sitting on the edge of it, and he asked her three questions. "How is thy bread?" said he. "Hard," said the girl, "but there is enough of it." "How are thy feet?" said he. "Cold," said the girl, "but they carry me where I need to go." "How is thy heart?" said he. "Light," said the girl, "for I have done nobody any harm." Then the little man gave her a loaf that was always soft and always full, a pair of shoes that were always warm, and a ring for her finger; and he went away.

The rich girl saw the shoes and the ring, and asked how she had come by them, and the poor girl told her. "Then I shall have the same," thought the rich girl, "and better." And the next morning she went to the well, and there sat the little grey man.

"How is thy bread?" said he. Now her bread was white and soft, and there was more than she could eat; but she remembered the poor girl's words and said, "Hard." "How are thy feet?" said he. She had fur-lined boots on, but she said, "Cold." "How is thy heart?" said he. And though she had pinched her little brother that very morning and lied to her mother about it, she said, "Light."

"Thou shalt have what thou hast asked for," said the little grey man, and went away.

When she got home her bread was as hard as wood, and stayed so, and no baker could make her a loaf that did not turn to wood in her hands. Her feet were as cold as stones, and no boots or stockings or fire could warm them. And her heart, which she had called light, grew lighter and lighter, until she felt it lifting inside her like a bubble; and one evening in the garden it lifted her off her feet altogether, and carried her up over the roof of her father's house, and away over the fields, crying, with her cold feet dangling, until she was no bigger than a lark.

What became of her nobody knows. But the poor girl lived long, and wore the warm shoes and ate the soft bread, and whenever she was asked a question she gave her own answer.""",
),
dict(
    id="N023",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a king who wanted to live forever.",
    title="The King Who Bought Years",
    moral_rules=["GE", "CR"],
    tone="dark",
    darkness=3,
    tale="""There was once a king who was so afraid of dying that he could not enjoy anything he had. One day a stranger with a long grey beard came to the palace and said, "Lord King, I can sell thee years. Not my own: the years of thy people. Every subject who gives thee one year of his life shall make thee one year younger, and thou shalt pay him a gold piece for it."

The king was delighted. He made it known that he would buy years, and at first only the poorest came, who needed the gold so badly that they did not mind growing a little older. The king grew younger, and his white hair turned grey.

When the first ten years were bought, he thought, "This is too slow," and he made a law that every subject should sell him one year whether he would or no. The people grew older and the king grew younger, and his grey hair turned brown.

When the second ten years were bought, he thought, "Still too slow," and he made a law that every subject should sell him ten years, and he stopped paying in gold. The people grew old before their time; the young men could not work the fields, and the children had grey hair, and the land grew poor and quiet. But the king grew so young that he was like a boy of fifteen, and he laughed, and thought he would live forever.

Then the stranger with the grey beard came back to the palace, and said, "Lord King, thou hast bought all the years there are in thy kingdom. There is no one left with any to sell."

"Then I shall stop," said the king, "for now I am young, and I shall stay young."

"No," said the stranger, "the years thou hast bought are not thine; they are only lent. Every one of thy people who dies before his time takes back the years thou hadst from him." And at that moment, all over the kingdom, the old men and the grey-haired children who had been worn out before their time began to die; and with every one of them the king grew older.

He grew old in an hour, and older in a day; but he did not die, because all the years he had bought were still being paid back, one by one. And it is said that he is still in his palace, in a chair by the window, older than any man who ever lived, waiting for the last of his debt to be paid; and that this will take a very long time, because he bought a great many.""",
),
dict(
    id="N024",
    status="approved",
    prompt_type="constrained_request",
    prompt="A funny tale about a stubborn farmer and a talking pig, under 400 words please.",
    title="The Farmer Who Knew Better",
    moral_rules=["HW"],
    tone="comic",
    darkness=0,
    tale="""There was once a farmer who was so stubborn that if you told him the sky was blue, he would go out and look, and come back and say it was grey. He had a pig who could talk, though it did not often bother.

One spring the pig said, "Master, do not plant the barley in the low field; it floods every April." "I know my own fields," said the farmer, and planted it there; and in April the river came up and drowned the barley. "That was the river's fault," said the farmer.

In the summer the pig said, "Master, do not sell the brown cow to the man with the yellow hat; he never pays." "I know a good man when I see one," said the farmer, and sold her; and the man with the yellow hat drove the cow away and never paid. "That was the hat's fault," said the farmer.

In the autumn the pig said, "Master, there is a hole in the roof of the barn, and the hay will rot." "I know my own barn," said the farmer, and did not mend it; and in the first rain the hay rotted. "That was the rain's fault," said the farmer.

In the winter the farmer had no barley and no cow and no hay, and nothing left but the pig; and he said, "Pig, I am very sorry, but I shall have to make sausages of thee."

"Master," said the pig, "do not do it."

"I know my own pig," said the farmer, and took down the big knife.

"Very well," said the pig, "but I must tell thee one thing first: whoever eats a talking pig will never be able to stop talking himself."

"Nonsense," said the farmer, and he made the sausages and ate them. And from that day the farmer could not stop talking, from morning till night, and all he could say was "The pig was right, the pig was right, the pig was right." The neighbours say it was the most sensible thing he ever said.""",
),
dict(
    id="N025",
    status="approved",
    prompt_type="moral_question",
    prompt="What's the point of being honest when cheaters seem to get ahead?",
    title="The Merchant's Scales",
    moral_rules=["CR", "GE"],
    tone="cautionary",
    darkness=2,
    tale="""There were once two merchants in the same market, who both sold flour. The one used honest scales, and was poor. The other had a little lump of lead hidden under the pan of his scales, so that every pound he sold was three ounces short; and he grew rich, and bought a house with glass windows, and laughed at his neighbour.

"Thou art a fool," he said to the honest one. "Nobody ever weighs his flour again at home."

But an old woman who bought from both of them did weigh her flour again at home. The first week she said nothing. The second week she said nothing. The third week she came to the rich merchant's stall and put down her bag and said, "Weigh me a pound, and this time weigh it truly."

"I always weigh truly," said the merchant, and put the flour on the pan, with the lead underneath it.

"Then let thy scales say so," said the old woman, and touched them with her finger.

From that moment the scales would not weigh flour any more. Whatever the merchant put on them, they weighed something else: they weighed the lies he had told, every one of them, and the pan sank down as if it held a millstone. The people in the market stopped and watched. He took the flour off, and the pan stayed down; he took the lead out from under it and threw it in the gutter, and the pan stayed down.

He carried the scales home and hid them in the cellar, but that night the house shook, and in the morning the cellar floor had given way, and the scales had sunk through it into the ground, and taken the house's corner with it. The next night another corner went, and the next night the glass windows cracked and fell out, for the scales were still sinking, and still weighing.

By the end of the month there was nothing left of the rich merchant's house but a deep hole in the ground, and the merchant had to sell his flour from a barrow, and nobody would buy from him, because they had all seen the scales.

The honest merchant stayed poor for a while. But the old woman bought from him, and told her neighbours, and they told theirs; and in time he had a house too, with ordinary windows. He never had a lump of lead under his scales, and they never sank an inch.""",
),
dict(
    id="N026",
    status="approved",
    prompt_type="dilemma",
    prompt="My neighbour's dog barks all night. Would it be so bad to do something nasty to it?",
    title="The Dog That Barked at Night",
    moral_rules=["CR", "KR"],
    tone="cautionary",
    darkness=2,
    tale="""There was once a rich farmer who could not sleep, because the old dog that belonged to the widow next door barked every night, sometimes once and sometimes for an hour together.

The first time, he went to the widow and said, "Keep thy dog quiet, or I will." The widow said, "He is old, and he barks at what he hears; I cannot stop his ears."

The second time, he threw a stone over the fence at the dog in the dark, and hit it on the leg, so that it limped ever after. But the dog went on barking.

The third time, he put a piece of meat with poison in it over the fence. In the morning the old dog was lying dead in the widow's yard, and the farmer slept very well that night, and the next night, and the next.

On the fourth night the wolves came out of the forest. They had come every winter for years, as far as the edge of the village; and every winter the old dog had heard them first, and barked, and the farmer's own dogs, who slept soundly, had woken and answered, and the wolves had turned back. But this year there was nobody to hear them first. They came quietly across the snow, and over the farmer's wall, and into his sheepfold; and in the morning there was not one sheep left alive, nor any of his own dogs, who had slept through it all.

The farmer stood in the red snow and could not believe it. "Why did nobody bark?" he said.

The widow was standing at her fence. "Somebody barked every night for twelve years," said she, "and thou didst not like the sound of it."

The farmer had to sell his land to buy more sheep, and he never could afford as many again. And for the rest of his life, he could not sleep at night, for he lay awake listening for the wolves; and there was nobody to listen for him.""",
),
dict(
    id="N027",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a clever servant girl and a greedy innkeeper.",
    title="The Innkeeper's Three Bills",
    moral_rules=["CW", "GE"],
    tone="trickster",
    darkness=1,
    tale="""There was once an innkeeper who was so greedy that he charged his guests for the air they breathed and the stairs they climbed, and his servant girl, who was clever, was paid nothing at all, because he said she ate more than she earned.

One evening three travellers came to the inn: a pedlar, a student, and a fat merchant with a heavy purse. The innkeeper rubbed his hands and said to the girl, "Tonight we shall make our fortune. Put water in their wine, and chalk in their bread, and in the morning bring me the bills."

In the morning the girl brought the bills, and the innkeeper read the first one. It said: "For one bed, one supper, one jug of water-and-wine: one penny." "One penny!" cried the innkeeper. "That is what it was worth," said the girl, "and the pedlar has paid it, and gone."

He read the second bill. It said: "For one bed, one supper, and one loaf of chalk-and-bread: one penny." "Another penny!" cried the innkeeper. "That is what it was worth," said the girl, "and the student has paid it, and gone."

He read the third bill, and it was so long that it reached the floor. It said: "For one bed, one supper, the air, the stairs, the candle, the chair, the shadow of the chimney, the sound of the rain, the sight of the moon from the window, and the time it took to read this bill: one hundred thalers." "Now that," said the innkeeper, "is a proper bill. Take it to the merchant."

"The merchant has already seen it," said the girl. "He said that an inn which charges for the moon must have been charging the whole town for years, and he has gone to fetch the magistrate."

And so he had. The magistrate came with the merchant and read the bill, and then went down into the cellar and found the chalk and the water-barrels, and the innkeeper's own books, in which every penny he had cheated was written down; for he was so greedy that he liked to count it.

The innkeeper was put in the stocks in the market for three days, with his long bill hung round his neck, and the town took his inn to pay back what he had stolen. The magistrate asked who could keep it honestly, and the merchant said, "The girl who writes true bills." So the servant girl became the innkeeper, and charged one penny for what was worth one penny; and the inn was full every night.""",
),
dict(
    id="N028",
    status="approved",
    prompt_type="moral_question",
    prompt="Why should you keep a secret someone trusted you with?",
    title="The Swan-Maiden's Name",
    moral_rules=["PB", "FC"],
    tone="wonder",
    darkness=2,
    tale="""There was once a goose-girl who kept her geese beside a lake, and every evening a white swan came down onto the water and turned into a maiden, and bathed, and then turned back into a swan and flew away. The goose-girl never told anyone; and one evening the swan-maiden came and sat beside her.

"Thou hast seen me every evening," said she, "and said nothing. So I will tell thee my name, which no one else in the world knows. Whoever speaks it aloud has power over me, and could keep me on the earth forever. Keep it, and I will bring thee a gift each year." And she whispered it in the girl's ear, and flew away.

The first year the swan-maiden brought her a feather that made her geese follow her without a stick. The second year she brought her a feather that made the wind blow warm on the meadow. And all that time the goose-girl kept the name to herself, though the other girls teased her and said she must have a secret sweetheart.

In the third year a young huntsman came to the lake, and the goose-girl fell in love with him. He saw the swan come down onto the water, and he said, "That is no swan; that is a fortune. Whoever could catch such a creature could sell it to the King. Dost thou know anything about her?" And because he was handsome, and because she wanted him to stay, she told him the name.

The huntsman hid in the reeds, and when the swan came down and turned into a maiden, he stood up and called her name aloud. She could not fly. She stood in the water and looked, not at the huntsman, but at the goose-girl; and then she let him lead her away.

The goose-girl ran after them and called, "Give her back, I did not mean it!" But the huntsman did not even turn round; he had what he wanted, and he had no more use for a goose-girl. And when she came back to the lake, the feathers had turned to ordinary goose-feathers, and her geese ran away from her, and the wind on the meadow was cold.

From that day, she found she could not keep anything: not a ribbon, not a penny, not a word. Everything she was given slipped out of her pocket and her hands, and every secret anyone told her came out of her mouth before she could stop it; so that in the end nobody told her anything at all.""",
),
dict(
    id="N029",
    status="approved",
    prompt_type="constrained_request",
    prompt="Tell me a tale where the hero wins without fighting anyone.",
    title="The Giant Who Could Not Sleep",
    moral_rules=["CW", "KR"],
    tone="wonder",
    darkness=1,
    tale="""There was once a giant who lived on the mountain above a town, and every night he came down and stamped through the streets and roared, so that nobody in the town could sleep, and the children cried, and the cows gave no milk. The King said that whoever could get rid of the giant should have a bag of gold and the house on the hill.

The first to try was a soldier with a sword. He went up the mountain and challenged the giant, and the giant picked him up between finger and thumb and threw him into the river. He came home wet, and that night the giant roared louder than ever.

The second was a huntsman with a bow. He shot an arrow at the giant from behind a rock, and the giant pulled it out of his arm like a splinter, and stamped on the rock, and the huntsman ran home without his bow. And that night the giant roared louder still.

The third was a shepherd's daughter, who had nothing but a pillow and a basket. "What wilt thou fight him with?" laughed the people. "I am not going to fight him," said she. "Nobody stamps and roars like that all night unless he cannot sleep."

She climbed the mountain and found the giant sitting at the mouth of his cave with red eyes, holding his head in his hands. "What dost thou want?" he growled.

"I have brought thee a pillow," said she, "for the rocks must be very hard."

The giant looked at her a long time. Then he took the pillow, which was no bigger than a handkerchief in his hand, and put it under his ear and lay down. It was not big enough, so she gathered moss and heather and stuffed it, and sat beside him, and sang the song her grandmother used to sing to the lambs. And the giant, who had not slept for a hundred years because no one had ever sung to him, closed his eyes, and snored, and slept.

He slept so long that the moss grew over him, and grass over the moss, and trees over the grass, until he was only a long green hill above the town, which rose and fell very slowly when you stood on it. The town slept every night after that, and the children stopped crying and the cows gave milk.

The shepherd's daughter got the bag of gold and the house on the hill. And every year, on the evening she had climbed the mountain, she went up and sat on the green hill and sang the lambs' song, so that the giant would not wake.""",
),
dict(
    id="N030",
    status="approved",
    prompt_type="dilemma",
    prompt="My grandmother tells the same old stories over and over. Do I really have to listen?",
    title="The Rhyme for the Bog",
    moral_rules=["HW", "OT"],
    tone="dark",
    darkness=2,
    tale="""There was once an old woman who lived with her two grandsons on the edge of a great bog, and every evening by the fire she told them the same story: how, when she was a girl, she had been lost in the bog at night, and had found her way out by a rhyme her own grandmother had taught her.

"Left at the birch, and right at the stone,
Step where the cotton-grass grows alone;
Never the green and never the bright,
And never follow a dancing light."

The elder grandson listened every time, though he knew it by heart. But the younger one rolled his eyes and said, "Grandmother, thou hast told us that a hundred times," and went out to play.

The second winter she told it again, and the elder listened, and the younger said, "If thou tellest it once more, I shall put my fingers in my ears." And he did.

The third winter she told it again, and the younger one did not even stay in the room. "Old women's stories," said he. "I can find my way anywhere."

That spring the two boys went across the bog to fetch a strayed calf, and the mist came down before they could get home, as thick as wool. The elder said, "Left at the birch, and right at the stone," and turned left at the birch. But the younger said, "That is the long way round. The path is over there, where the grass is greenest." And he went towards the green.

The elder called after him, "Never the green and never the bright!" but the younger did not listen, for he never had. And in the mist a little light began to dance ahead of him, bobbing and twinkling as if someone were carrying a lantern home; and he called out "Hallo!" and followed it.

The elder brother came home in the dark with the calf, stepping only where the cotton-grass grew. The younger did not come home at all. When the mist lifted, they found his cap floating on a bright green pool in the middle of the bog, and that was all they ever found.

The old woman did not tell the story again after that. But the elder grandson told it to his own children every evening by the fire, the same way every time; and they listened.""",
),
]
