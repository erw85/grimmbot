# New Grimm-style tales, batch 5 (written in a Claude Code session, no API).
# Adds tone control (a gentle bedtime tale when asked), very short fables, and
# more everyday questions. Three rounds with a different third; the ending
# carries the moral. Themes avoid the evaluation prompts.
# Build with: python scripts/build_new_tales.py

TALES = [
dict(
    id="N031",
    status="approved",
    prompt_type="moral_question",
    prompt="Is it really so bad to never say thank you?",
    title="The Boy Who Never Said Thank You",
    moral_rules=["CR", "KR"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a rich farmer's son who had everything he wanted, and so it never came into his head to thank anyone for anything.

One day he was lost in the forest, and an old woman who lived there in a hut gave him a bowl of milk. He drank it and wiped his mouth and walked off. "That one has a hole in his manners," said the old woman, "and things will fall through it."

The next week he was lost again, and the old woman showed him the path home. He walked down it without turning round. "The hole is getting bigger," said the old woman.

The third time he came by, it was winter, and he was cold, and the old woman gave him a red woollen cap she had knitted. He put it on and went away whistling. "Now," said the old woman, "we shall see what falls through."

When he got home, he found that the red cap was gone from his head, though he had not felt it go. The next morning his good boots were gone from beside the bed, and his coat from the hook, and his knife from his pocket; and day after day, one by one, the things he had been given disappeared, as if they had slipped through a hole in the world. His father's horse walked out of the stable and did not come back. The bread his mother baked was gone before he could eat it.

At last he had nothing left but the shirt he stood up in, and he went back into the forest, cold and hungry, to the old woman's hut.

"Mother," he said, "everything I am given is lost."

"Everything thou art given and dost not thank for," said she, "goes back where it came from. Gifts are like birds; if no one says a kind word to them, they fly home."

She gave him a crust of bread. He held it in his hand and looked at it, and it was the hardest word he had ever said, but he said, "Thank you."

The crust stayed in his hand. And from that day the things he was given stayed with him, as long as he remembered; but the red cap, and the horse, and the boots never came back, for he had not thanked anyone for them in time.""",
),
dict(
    id="N032",
    status="approved",
    prompt_type="constrained_request",
    prompt="Tell me a gentle bedtime tale for a five-year-old. Nothing scary, please.",
    title="The Little Hedgehog's Blanket",
    moral_rules=["KR"],
    tone="wonder",
    darkness=0,
    tale="""There was once a little hedgehog who lived under a hedge at the edge of a meadow, and when the first cold night of autumn came, he had no blanket to sleep under.

So he set out to find one. First he met the sheep, who had wool enough for a hundred blankets. "Sheep, sheep," said he, "may I have a little wool to keep me warm?" "Gladly," said the sheep, "but thy prickles will pull it all to pieces." And so they did.

Then he met the hen, who had soft feathers. "Hen, hen," said he, "may I have a few feathers to keep me warm?" "Gladly," said the hen, "but they will blow away in the wind." And so they did.

Then he met the old oak-tree, who was dropping his leaves one by one onto the grass. "Oak, oak," said the hedgehog, "may I have some of thy leaves?"

"Take as many as thou wilt," said the oak, "for I am going to sleep for the winter, and I shall not need them till spring."

So the little hedgehog gathered the oak's brown leaves, one by one, and carried them home on his prickles, which were just right for carrying leaves. He made a heap of them under the hedge, and crept into the middle, and it was the warmest, softest blanket in the whole meadow.

"Thank you, oak," he said, with his nose just peeping out.

"Sleep well, little one," said the oak, and yawned a great creaking yawn.

And the hedgehog curled up into a ball, and the oak-tree closed his eyes, and they both slept all winter long, until the spring sun came and tickled their noses and woke them up again.""",
),
dict(
    id="N033",
    status="approved",
    prompt_type="dilemma",
    prompt="Kids at school are mean to my son because he's small. How do things like that end?",
    title="The Charcoal-Burner's Smallest Son",
    moral_rules=["HW", "KR"],
    tone="wonder",
    darkness=1,
    tale="""There was once a charcoal-burner who had seven sons, and the youngest was so small that the other boys of the village called him Thimble, and pushed him into the ditch whenever they passed him.

The first time, they pushed him in and laughed, and he climbed out and said nothing. The second time, they took his bread as well, and threw it to the dogs, and he climbed out and said nothing. The third time, they pushed him in and sat on the edge and said, "Stay down there, Thimble; that is where small things belong."

Now that winter the miller's big son, who was the leader of them all, went with two friends into the old mine on the mountain to look for silver, though they had been told never to go there. The roof fell in behind them, and the opening was blocked, all but a crack no wider than a man's hand. The villagers came with picks and shovels, but every time they dug, more stones fell, and they were afraid to dig more.

Then the charcoal-burner's smallest son said, "I can get through that crack." And before anyone could stop him, he took a candle and a rope and wriggled into the mountain.

He crept a long way in the dark, through places where a cat could hardly have gone, until he found the three boys sitting in a hollow with their candle burnt out, cold and crying. "Who is that?" they said. "It is Thimble," said he, "the one who belongs down here." And he tied the rope to each of them, and showed them a narrow side-passage that he had found, where small feet could find a way round the fallen stones; and he went first, and they followed where he had gone, squeezing and scraping, until all four of them came out into the snow.

After that nobody in the village pushed Thimble into the ditch. The miller's son, who had been the worst of them, carried the charcoal-burner's sacks for him every market day for a year, without being asked; and when Thimble grew up, he was still small, but he was the man the whole village sent for when something was lost in a place too narrow for anyone else.""",
),
dict(
    id="N034",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a wishing stone.",
    title="The Richest Man in the Village",
    moral_rules=["GE"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a hard-hearted landlord who found a smooth black stone in his field, and when he picked it up, a voice inside it said, "Three wishes, and no more."

He thought for a long time. Then he said, "I wish for the finest house in the village." And it was so; but the next morning he saw that his house was finest because the smith's house had fallen down in the night, and the smith and his family were sleeping in the street. The landlord only shrugged, and thought, "They should have built better."

He thought again, and said, "I wish for the fattest cattle in the village." And it was so; but the next morning he saw that his cattle were fattest because every other cow in the village had grown thin, and the children had no milk. The landlord only shrugged, and thought, "They should have fed them better."

Then he thought of the best wish of all, and said, "I wish to be the richest man in the village." And the stone said, "It is granted," and crumbled into sand in his hand.

The next morning he went out to see how much richer he had grown. His money-box was no fuller; his fields were no wider. But the street was very quiet. The smith had gone, and the baker, and the shepherd, and the widow at the end of the lane; one by one, in the night, every family in the village had packed up what little they had and walked away to look for a kinder place to live. Their doors stood open and their hearths were cold.

So it was true: he was the richest man in the village, for he was the only one. There was no one to bake his bread, or shoe his horse, or mind his fat cattle, or buy anything he had to sell; and his money was worth no more than the sand in his hand.

He lived there alone in the finest house for the rest of his life. And on still evenings, the people in the next valley said, you could hear him counting his money in the empty village, very carefully, so as not to lose track; for there was nobody else to count it to.""",
),
dict(
    id="N035",
    status="approved",
    prompt_type="moral_question",
    prompt="Should you help someone who was cruel to you?",
    title="The Neighbour on the Ice",
    moral_rules=["KR", "CR"],
    tone="dark",
    darkness=2,
    tale="""There were once two neighbours who lived on either side of a frozen lake. The one was a poor fisherman's daughter, and the other was a rich man who hated her, because her father's nets caught more fish than his.

The first winter, he broke her nets in the night. The second winter, he told the market that her fish were rotten, so that nobody would buy them. The third winter, he drove her geese out onto the thin ice, so that they fell through and drowned.

Then one day in the spring, when the ice was cracking, the rich man was crossing the lake to save himself the long way round, and the ice broke under him. He hung on to the edge, shouting, and the cold water pulled at his coat. Nobody came but the fisherman's daughter.

She stood on the bank and thought of her nets, and her fish, and her geese. Then she lay down flat on the ice and pushed a long pole out to him, and pulled him out, and helped him home, and sat him by his fire.

"I will pay thee back for this," said the rich man, with his teeth chattering, "everything I owe thee."

But when he was warm again, he thought it over, and said to himself, "Why should I pay her? She did it of her own free will. And now she knows I owe her my life, she will always have that over me." So instead of paying her, he told the village that she had broken the ice on purpose, to drown him, and that he had only escaped by his own strength.

That summer he took his boat out on the lake, the same lake, to lay his nets, and a storm came up out of a clear sky. The boat filled and sank, and he sank with it, in the same place where the ice had broken. And this time nobody was standing on the bank, for nobody in the village wanted to be the one who saved him.

The fisherman's daughter heard of it and was sorry, though she did not weep. Her nets were never broken again, and the village came back to buy her fish. And when people asked her why she had pulled him out, the first time, she only said, "Because he was drowning. What he did afterwards was his own business.\"""",
),
dict(
    id="N036",
    status="approved",
    prompt_type="constrained_request",
    prompt="Tell me a dragon tale in the style of the Brothers Grimm, about 600 words.",
    title="The Dragon's Three Questions",
    moral_rules=["CW", "HW"],
    tone="wonder",
    darkness=2,
    tale="""There was once a kingdom where a dragon lived in a cave on the mountain, and every year at midsummer the King had to send him a young girl, or the dragon would burn the corn in the fields and the roofs of the town. One year the lot fell on the King's own daughter. The King proclaimed that whoever saved her should have her for his wife and half the kingdom besides.

Three young men came forward. The first was a knight in shining armour. The second was a rich merchant's son. The third was a swineherd, who had nothing but a stick and his wits.

The knight rode up the mountain first, and the dragon put out its great head and said, "Before thou fightest me, answer three questions. What is heavier than gold? What is sharper than a sword? What is hotter than my breath?" The knight said, "Nothing is heavier than gold, nothing is sharper than my sword, and nothing is hotter than thy breath," and drew his sword. The dragon breathed on him once, and that was the end of the knight.

The merchant's son went up second, with a cart full of treasure. "I have not come to fight," said he, "but to buy the princess back." The dragon asked him the same three questions, and he said, "A cartful of gold is heavier than a purse of gold, a new sword is sharper than an old one, and my offer is hotter than thy breath." The dragon took the cart, and swallowed the merchant's son with it.

Then the swineherd went up, with his stick over his shoulder, and sat down on a rock in front of the cave.

"Answer my three questions," said the dragon, "or I shall eat thee as I ate the others. What is heavier than gold?"

"A promise," said the swineherd, "for gold can be put down, and a promise must be carried till it is kept."

"What is sharper than a sword?" said the dragon.

"Hunger," said the swineherd, "for a sword cuts once, and hunger cuts every day."

"What is hotter than my breath?" said the dragon.

"Shame," said the swineherd, "for thy breath only burns the outside of a man."

The dragon was silent for a long time. Then it said, "No one has ever answered rightly before. Now I must keep my own promise, which is heavier than gold: whoever answered rightly was to have what I guard." And it went back into its cave and brought out the princess, unharmed, and set her down beside the swineherd.

"And what of thy hunger, which is sharper than a sword?" said the swineherd.

"That," said the dragon, "will have to wait for someone who answers wrongly." And it went back into the cave, and was never seen in the town again, for no one ever went up the mountain to ask it anything.

So the swineherd married the princess and got half the kingdom, and he ruled it well, for he knew the answer to most questions; and when he did not know, he said so, which was rarer still.""",
),
dict(
    id="N037",
    status="approved",
    prompt_type="dilemma",
    prompt="My friend cheated at a board game to win. Is it worth calling him out over a game?",
    title="The Loaded Dice",
    moral_rules=["CR", "CW"],
    tone="trickster",
    darkness=2,
    tale="""There was once a young man who would rather win than eat, and he had a pair of dice with a little lead inside them, so that they always came up sixes when he threw them. He played with everyone in the inn, and won every time; and when people said, "Thy luck is very good," he only laughed and said, "It is only a game."

The first night he won a farmer's pig. The second night he won a pedlar's whole pack. The third night a stranger in a black hat sat down across the table and said, "I will play thee for everything thou hast won, and everything thou hast besides."

The young man threw his dice, and they came up sixes. The stranger threw his own, and they came up sixes too. The young man threw again, and sixes. The stranger threw again, and sixes. They threw all night, and every throw was sixes, until the candles burned down and the innkeeper went to bed.

Then the stranger said, "We cannot go on like this. Let us change dice." And he pushed his own dice across the table and took the young man's.

The young man threw the stranger's dice, and they came up ones. He threw again, and ones. The stranger threw the young man's dice, and they came up sixes, as they always did. In a quarter of an hour the young man had lost the pig, the pack, his own horse, his coat, his boots and the house his father had left him.

"Thou hast cheated me!" he cried. "There was something wrong with those dice."

"There was," said the stranger, getting up, "and there was something wrong with thine. It was only a game." And he went out with everything, and nobody in the town ever saw him again.

But the people in the inn had watched the whole night, and seen whose dice always came up sixes. In the morning they cut open the young man's dice and found the lead inside, and from that day no one in that country would play with him, or trade with him, or lend him so much as a penny. He walked out of the town barefoot, and the farmer got his pig back, and the pedlar his pack; and the dice were nailed to the inn door, where they are still.""",
),
dict(
    id="N038",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a girl who could understand the birds.",
    title="What the Sparrows Said",
    moral_rules=["KR", "CW"],
    tone="wonder",
    darkness=1,
    tale="""There was once a girl who kept the bird-table in front of her grandmother's cottage full of crumbs every winter, even when there was not much bread in the house. One morning, as she put out the crumbs, she found she could understand everything the sparrows were saying.

"There goes the girl who feeds us," said one. "It is a pity about the pedlar."

"What pedlar?" said the girl.

The sparrows were startled, but they told her: "A pedlar is coming this afternoon with a red box of ribbons. He will sell thee a ribbon cheap, and while thou art choosing it, he will look round the cottage for thy grandmother's silver spoons." So when the pedlar came that afternoon with his red box, the girl bought nothing, and stood in the doorway the whole time, and he went away cross.

The next spring the sparrows said, "There goes the girl who feeds us. It is a pity about the well." And they told her that the rope of the well was rotten inside, though it looked sound. So she would not let her grandmother draw water that day, and when they pulled on the rope it broke, and the bucket fell to the bottom.

The next autumn a fine young man rode up to the cottage and asked the girl to marry him, and said he had a great house in the town. The girl looked at the bird-table, and the sparrows were all quiet.

"Well?" she whispered to them.

"We have not been to the town," said the sparrows. "Ask the town birds."

So she said to the young man, "Come back in a week," and that week she put out crumbs for every bird that came, and asked them all. And a pigeon from the town told her that the young man had no great house at all, only debts, and a wife already in the next town, whom he had married for her money.

When he came back, she said no, and told him why, and he rode away so fast that his hat fell off. The girl married the miller's son instead, who had no great house either, but who kept the bird-table full when she was busy; and the birds never had anything bad to say about him.""",
),
dict(
    id="N039",
    status="approved",
    prompt_type="moral_question",
    prompt="Is it wrong to read someone else's letters if you're curious?",
    title="The Sealed Letters",
    moral_rules=["FC"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a lord who sent his servant to the town every week with a sealed letter, and said, "Carry it, and do not open it."

The first week the servant carried it and did not open it. The second week he held it up to the light, but the paper was thick and he could not see through it. The third week he was so curious that he warmed the seal over a candle, and lifted it carefully, and read the letter, and sealed it again so that no one could tell.

The letter said: "Dear brother, the man who brings this is the most trustworthy servant I have ever had, and when I die I shall leave him the farm by the river."

The servant was so pleased that he could hardly walk straight. The next week he opened the letter again, and it said: "Dear brother, I am thinking of leaving him the mill as well."

The week after, he did not even wait till he was out of sight of the house; he opened it at the gate. And the letter said:

"Dear brother, the man who brings this has been opening my letters. I wrote the last two only to find out. Whoever reads what is not meant for him shall have no letters of his own, and no one shall trust him with a word."

The servant dropped the letter and turned round, and the lord was standing at the window, watching him.

He lost his place that same day, and got neither the farm nor the mill. And it happened just as the letter said: wherever he went afterwards, he found that he could not keep anything that was written down. Every letter that came to him blew out of his hands before he could open it, and every page he tried to read turned blank as soon as he looked at it. He never had a letter of his own again; and when anyone in that country had a secret, they said, "Do not tell him. He reads things.\"""",
),
dict(
    id="N040",
    status="approved",
    prompt_type="constrained_request",
    prompt="A very short fable about a snail and a swallow.",
    title="The Snail and the Swallow",
    moral_rules=["HW"],
    tone="fable",
    darkness=1,
    tale="""A swallow sat on a fence in the summer and laughed at a snail climbing the post. "In the time it takes thee to climb that post," said she, "I could fly to the river and back a hundred times. What use is a creature that carries its house on its back and cannot go anywhere?"

The snail said nothing, and climbed on.

In the autumn the swallow laughed again. "I am flying south," said she, "over the mountains and the sea, to where it is always warm. Thou wilt freeze."

The snail said nothing, and went on eating his leaf.

The swallow flew away. Over the mountains the wind caught her and threw her about, and over the sea the rain beat her down, and she flew until her wings were sore and she was so tired that she fell into the waves and only just struggled out again. And all the while the snail drew himself into his shell, under the leaves at the foot of the post, and sealed the door, and slept the whole winter long without moving.

In the spring the swallow came back, thin and ragged, and found the snail climbing the post again as if nothing had happened.

"How didst thou live through the winter?" she said.

"I stayed at home," said the snail. "It is the one thing I am good at.\"""",
),
]
