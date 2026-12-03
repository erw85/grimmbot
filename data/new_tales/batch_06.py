# New Grimm-style tales, batch 6, the last of the planned 50 (written in a Claude
# Code session, no API). Fills remaining gaps: a kind witch, animals only, a
# genuinely grey question, a sad ending with no deaths. Themes avoid the
# evaluation prompts.
# Build with: python scripts/build_new_tales.py

TALES = [
dict(
    id="N041",
    status="approved",
    prompt_type="moral_question",
    prompt="Does it matter if you break a small promise to a child?",
    title="The Ribbon from the Market",
    moral_rules=["PB"],
    tone="cautionary",
    darkness=2,
    tale="""There was once a ferryman who had a little daughter, and every market day, as he set off for the town, she asked, "Father, wilt thou bring me a ribbon?" And every time he said, "Yes, yes, a red one," and every time he forgot.

The first time she cried a little. The second time she did not cry, but she watched the road for a long while. The third time, when he came home with no ribbon, she only said, "I knew thou wouldst forget," and went on with her sewing.

That spring the river rose higher than anyone had ever seen it. The ferryman, out on the water, saw the great wave of flood coming down from the mountains, and he rowed home as fast as he could and ran into the cottage, and called, "Child, come with me, quick, up to the hill! The water is coming!"

But the girl looked up from her sewing and said, "Thou always sayest things, Father," and did not move.

"This time it is true!" he cried. "I promise!"

"Thou hast promised before," said she.

Then he did not waste another word. He picked her up, sewing and all, and carried her up the hill on his back, with the water roaring into the valley behind them; and they stood at the top and watched the cottage and the ferry-boat go swirling away together.

They were both alive, and that was a great deal. But the ferryman had seen, in that moment at the door, what his little promises had cost; and from that day, he never again said "yes" to her unless he meant it, and he never once came home from market without what he had said he would bring. It took him seven years before she stopped watching his hands when he came through the door, to see if they were empty.""",
),
dict(
    id="N042",
    status="approved",
    prompt_type="dilemma",
    prompt="My landlord won't fix anything but keeps raising the rent. What happens to people like that?",
    title="The Landlord's Roof",
    moral_rules=["GE", "CR"],
    tone="cautionary",
    darkness=2,
    tale="""There was once a landlord who owned a long row of cottages, and he never mended anything in them, but every autumn quarter-day he raised the rent.

The first year the tenants said, "The roof leaks onto our beds." The landlord said, "Then sleep under the table," and raised the rent.

The second year they said, "The chimney smokes so that the children cough all winter." The landlord said, "Then open the window," and raised the rent again.

The third year they said, "The beams are rotten, and the walls are cracking from top to bottom." The landlord said, "Then you had better pay me well, for I shall have to sell the place soon," and raised the rent a third time.

Then the tenants packed up their few things and left, every one of them, for they could pay no more. The landlord laughed. "There will be others," he said, "there are always others." And because he was too mean to pay for a night's lodging in the town while he looked for new tenants, he moved into the best of the empty cottages himself.

That night it rained. The water came through the roof onto his bed, so he slept under the table. The chimney smoked so that he coughed and coughed, so he opened the window, and the wind came in and blew out his candle. And towards morning, the rotten beams, which had been holding up the roof only because the tenants had propped them with their own poles and wedges, which they had taken away with them, gave way all at once.

The neighbours dug him out in the morning. He was alive, but both his legs were broken, and he could never climb stairs again. The row of cottages fell down one by one over the next year, and nobody would buy the land, for they said it was unlucky. And the landlord lived out his days in a single room at the inn, which he could barely afford; and every quarter-day, without fail, the innkeeper raised the rent.""",
),
dict(
    id="N043",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a witch who is actually kind.",
    title="The Witch at the Wood's Edge",
    moral_rules=["KR", "CR"],
    tone="wonder",
    darkness=2,
    tale="""There was once an old woman who lived alone at the edge of the wood, with a black hen and a crooked chimney, and the people of the village said she was a witch. The children threw stones at her door, and the women crossed the road when she passed.

Only one girl, a tanner's daughter, did not throw stones. When the old woman's hen got out, she caught it and brought it back; and the old woman said, "Thou hast a good heart. If ever thou art in need, knock three times."

That winter a sickness came to the village, and the tanner's daughter's little brother lay burning with fever. The doctor from the town shook his head. So the girl ran through the snow to the edge of the wood, and knocked three times. The old woman gave her a bundle of dried leaves and said, "Boil them, and give him the water to drink, a spoonful every hour." The boy drank, and by morning the fever had broken.

Then all the people of the village came to the girl's door and said, "Where didst thou get the medicine?" And when she told them, they said, "It was witchcraft. She has bewitched the boy, and the sickness is her doing too." And that night they went with torches to the edge of the wood, to burn the old woman out.

But the cottage was empty. The old woman had gone, with her black hen, and taken nothing else; and on the table lay a heap of the same dried leaves, enough for the whole village, and a note that said, "A spoonful every hour."

The people were ashamed, but they were also sick, so they took the leaves. Most of them got well. And they never found the old woman again, though in later years, when sickness came, they went to the edge of the wood and knocked three times on the empty door, and called her name, and nobody ever answered.

The tanner's daughter learned which leaves they were, and dried them every summer, and became the one the village sent for when anyone was ill. And when people began to call her a witch, as they always do, she only smiled, and kept a black hen.""",
),
dict(
    id="N044",
    status="approved",
    prompt_type="constrained_request",
    prompt="Tell me a tale with only animals in it, and give it a harsh ending.",
    title="The Magpie's Nest",
    moral_rules=["GE", "CR"],
    tone="fable",
    darkness=2,
    tale="""A magpie lived at the top of a tall ash-tree, and she could not see anything bright without wanting it.

In the spring she stole the finch's shiny beetle, which the finch had caught for her young ones, and carried it up to her nest. The finch cried, and the magpie laughed.

In the summer she stole the crow's silver button, which the crow had found in the road and was very proud of, and carried it up to her nest. The crow cawed, and the magpie laughed.

In the autumn she stole the jay's acorns, every one of them, which the jay had hidden for the winter, and carried them up to her nest, though she did not even like acorns; she only liked having them. The jay screamed, and the magpie laughed.

Her nest grew so heavy with stolen things that the branch it sat on began to creak. "It is only the wind," said the magpie, and went on stealing: a ring, a thimble, a fish-hook, a piece of red glass, until the nest was the heaviest thing in the whole wood.

Then one night in the first winter storm, the branch gave way with a crack. The nest fell, with the magpie and all her young ones asleep in it, and the weight of everything she had stolen fell on top of them; and in the morning there was nothing at the foot of the ash-tree but a heap of bright things, and a few black-and-white feathers sticking out from underneath.

The finch, the crow and the jay came and looked. Then the finch took back her beetle, and the crow took back his button, and the jay took back her acorns; and the rest they left lying where it was, for none of it was theirs.""",
),
dict(
    id="N045",
    status="approved",
    prompt_type="moral_question",
    prompt="Why is it wrong to waste food?",
    title="The Crusts in the Ditch",
    moral_rules=["GE", "OT"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a rich baker's wife who threw away more bread than most families ate. She cut the crusts off every loaf and tossed them in the ditch behind the bakery, and if a loaf was the least bit burnt, the whole of it went in the ditch too.

The first year a poor widow came and asked if she might take the crusts from the ditch for her children. "Take them," said the baker's wife, "but do not let anyone see thee, or they will think we sell bad bread."

The second year a beggar boy asked if he might sleep by the bakery wall, where the ovens kept it warm, and eat from the ditch. "Sleep where thou wilt," said the baker's wife, "but keep out of sight."

The third year the harvest failed. There was no corn in the whole country, and the bakery had no flour, and the baker's wife, with all her money, could buy no bread, for there was none to buy. She went hungry for a week, and then for another, and then she went out behind the bakery to see if anything was left in the ditch.

The ditch was empty. But down at the end of the lane, the poor widow's cottage had smoke coming out of its chimney, and when the baker's wife knocked, the widow opened the door, and there on the table were rows and rows of dried crusts, all the crusts of three years, which she had gathered and dried and kept in sacks against a bad year.

"Thou mayst have some," said the widow, "if thou wilt sit at my table and eat them with us."

So the baker's wife sat at the widow's table, between the beggar boy and the widow's children, and ate her own crusts that she had thrown away; and she said they were the best bread she had ever tasted. When the good years came back, she never again cut a crust off a loaf, and what was left over she carried to the end of the lane herself.""",
),
dict(
    id="N046",
    status="approved",
    prompt_type="dilemma",
    prompt="My brother and I haven't spoken in years over an inheritance. Is it worth making up?",
    title="The Boundary Stone",
    moral_rules=["OT", "CR"],
    tone="dark",
    darkness=2,
    tale="""There were once two brothers who inherited a field from their father, and they divided it in two with a boundary stone in the middle. But each of them thought the other's half was the bigger.

The first night, the elder brother crept out and moved the stone a foot towards his brother's side. The second night, the younger crept out and moved it two feet back. And so it went on, night after night, year after year; the stone went to and fro across the field, and the brothers did not speak, though they passed each other every day on the road.

Their wives said, "Make it up; life is short." Their neighbours said, "The stone has walked further than either of you." But each brother said, "Let him come to me first."

At last the elder brother fell ill, and lay in bed, and thought about the field. One night he got up, though he was weak, and went out with a lantern; for he had decided to move the stone back to where their father had set it, and then to go and knock on his brother's door. But when he got to the middle of the field, there was his brother, kneeling by the stone with a lantern of his own, trying to move it back as well.

They looked at each other. Neither of them could think how to begin. And while they stood there, the elder brother's strength gave out, and he fell down by the stone, and died before the younger could reach him with a word.

The younger brother buried him under the boundary stone, at the exact middle of the field, where their father had put it. Then he took down the fence and ploughed the whole field as one, and gave half of everything it grew to his brother's widow and children for as long as he lived. But he never forgave himself for that night, when he had been one step away, and had waited for his brother to speak first.""",
),
dict(
    id="N047",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a mirror that shows the truth.",
    title="The Lord's Glass",
    moral_rules=["CR", "HW"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a proud lord who bought a tall mirror from a travelling pedlar, and the pedlar said, "This glass shows everyone exactly as they are inside."

The lord hung it in his great hall and called his courtiers in one by one. The first was his steward, who always smiled and said yes. In the glass he was a fat grey rat, with his paw in the lord's money-chest. The lord had him thrown out of the castle.

The second was his chief huntsman, who always boasted of the boars he had killed. In the glass he was a rabbit, trembling under a bush. The lord laughed at him and sent him away to keep the hens.

The third was a kitchen girl who had come in to sweep the floor. In the glass she was exactly herself, a kitchen girl with a broom, only somehow standing a little straighter. "What dull glass," said the lord, and let her go back to the kitchen.

Then his whole court said, "Lord, now look in it thyself." But the lord would not; he said a lord had no need to see what he already knew. And he had a curtain hung over the glass, and kept his court away from it.

But one night he could not sleep, and he crept down to the great hall with a candle and drew back the curtain, just a little. In the glass stood a small, hungry child in rags, holding out its hands to everyone who passed and getting nothing; for that was what his pride had been covering all his life.

He let the curtain fall. In the morning he had the mirror carried out and smashed. But every piece of it, even the smallest, still showed him the hungry child; and he could not get away from the pieces, for wherever he went there was always some bit of glass in the road or a puddle that showed the same.

The steward came back in the end, and the huntsman, for the lord did not care to look closely at anyone any more. Only the kitchen girl, who had no reason to be afraid of any glass, became housekeeper, and kept the whole castle in order till the end of his days.""",
),
dict(
    id="N048",
    status="approved",
    prompt_type="constrained_request",
    prompt="A very short, funny tale about a lazy cat and a busy mouse.",
    title="The Cat Who Waited",
    moral_rules=["HW", "CW"],
    tone="comic",
    darkness=0,
    tale="""A cat lay all day by the stove and said, "Why should I chase mice? Sooner or later one will run right past my nose."

A mouse lived in the wall behind the stove, and was busy from morning till night, fetching crumbs and cheese-rinds and straw for her nest.

The first day she ran past the cat's tail. The cat opened one eye and said, "Not yet; I am too comfortable." The second day she ran past the cat's paws. The cat opened both eyes and said, "Not yet; I am too warm." The third day she ran right past the cat's nose, carrying a whole piece of bacon rind.

"Now!" said the cat, and stretched, and yawned, and got up, and turned round twice, and sat down again, and looked.

The mouse was gone, the bacon rind was gone, and the hole in the wall was stuffed with straw.

That winter the mouse grew so fat on what she had stored that she could hardly get through her own door. And the cat lay by the stove and grew thinner, and every day said, "Sooner or later one will run past my nose." Which was quite true; but by then he was too thin and slow to do anything about it.""",
),
dict(
    id="N049",
    status="approved",
    prompt_type="moral_question",
    prompt="Is it ever right to steal from a rich person to feed your family?",
    title="The Miser's Granary",
    moral_rules=["GE", "CW", "OT"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a famine year, when the poor had nothing to eat, and a rich miser kept his great granary full of corn and locked it with three locks, waiting for the price to rise.

A poor woodcutter, whose children were too weak to cry, went to the miser and said, "Lend me one sack, and I will work for thee a whole year to pay it back." The miser said, "The price is going up; come back next month." He went a second time, and the miser said, "Come back when thou hast money." He went a third time, and the miser set the dogs on him.

That night the woodcutter took his axe and went to the granary, and cut a hole in the back wall, and took one sack of corn, no more, and carried it home, and fed his children.

In the morning the miser found the hole, and followed the trail of spilled corn to the woodcutter's door, and dragged him before the judge. "He is a thief," said the miser, "and should hang."

The judge looked at the woodcutter's children, and then at the miser, and said, "He took one sack. How many sacks are in thy granary?"

"Three hundred," said the miser.

"And how many families in this town have no bread?"

"That is not my business," said the miser.

"It is now," said the judge. "The woodcutter stole, and he shall work for thee a whole year to pay for the sack, as he offered to in the first place. But thou hast let a town go hungry with three hundred sacks behind three locks. Since the corn is not yet sold, the town shall buy it from thee today, at last year's price, which is all it is worth."

So the woodcutter worked a year for the miser, and paid his debt honestly. And the miser got last year's price for his corn and no more, and was so angry about it that he never ate a meal in peace again. But the town lived through the famine, and when the woodcutter's year was over, the people of the town came and cut his wood for him for a week, for nothing.""",
),
dict(
    id="N050",
    status="approved",
    prompt_type="constrained_request",
    prompt="Tell me a winter tale with a sad ending, but nobody dies.",
    title="The Lantern on the Hill",
    moral_rules=["OT"],
    tone="wonder",
    darkness=1,
    tale="""There was once a girl whose twin brother went away to sea, and on the night he left he said, "Every winter, light a lantern on the hill above the harbour, and I shall see it from the ship and know the way home."

So every winter, when the dark came early, she climbed the hill with a lantern and hung it on the old thorn-tree, and sat beside it in the cold until midnight, watching the sea.

The first winter no ship came. The second winter a ship came, but he was not on it; the sailors said he had gone ashore in a warm country, and liked it there. The third winter a letter came instead of a ship. It said that he had married a merchant's daughter in the south, where it never snowed, and had a little house with a lemon-tree, and that he thought of her often, and was very happy, and would surely come home one day for a visit.

She read the letter by the light of the lantern, sitting under the thorn-tree, and then she folded it very small and put it in her pocket.

Everyone in the village said, "Now thou canst stop climbing the hill." But she did not stop. Every winter she went up with the lantern, and hung it on the thorn-tree, and sat beside it until midnight; and the fishing-boats coming home late in the snow steered by it, and were glad of it, though it had not been lit for them.

She grew old doing it. Her brother never came home, not even for a visit, though he wrote every few years, kind short letters about the lemon-tree. And when she was too old to climb the hill herself, a fisherman's boy carried the lantern up for her, and lit it, and she watched it from her window, a small yellow light on the hill above the dark harbour, still showing the way home to anyone who wanted it.""",
),
]
