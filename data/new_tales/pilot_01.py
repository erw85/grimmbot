# New Grimm-style tales, pilot batch 1 (written in a Claude Code session, no API).
# Each entry is one training example: a user message and the tale as the reply.
# Build data/new_tales.jsonl from these files with: python scripts/build_new_tales.py
#
# Fields: id, prompt_type (moral_question | dilemma | story_request | constrained_request),
#         prompt, title, moral_rules (codes as in save_tags.py), tone, darkness, tale

TALES = [
dict(
    id="N001",
    status="approved",
    prompt_type="moral_question",
    prompt="Is it really so wrong to peek at something you've been told never to look at?",
    title="The Grey Box",
    moral_rules=["FC"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a shepherd who had seven sheep and nine mouths to feed, and one evening he said to his daughter, "Thou art fourteen years old, and it is time thou didst earn thy bread." So she put on her shoes and went into the forest, and there she came to a little house with a grey roof, and in it sat an old woman spinning.

"Good evening, mother," said the girl. "Have you work for one who is willing?"

"I have work enough," said the old woman, "and bread enough, and a bed by the stove. Thou shalt sweep my floor, and fetch my water, and feed my three black hens; and all that is in the house thou mayst touch, save only the grey box that stands beneath my bed. That thou shalt never open, not so much as the width of a hair."

The girl promised, and served her well. She swept the floor until it shone, and fetched the water before the sun was up, and the three black hens grew so fat that they could hardly walk. The old woman was content with her, and every evening gave her a piece of bread with honey on it.

When the first year was over, the old woman went away for a day, and said, "Mind the house, and mind the box." The girl swept and fetched and fed, and when she passed the bed she looked at the grey box and thought, "What can there be in it?" But she went on with her work, and when the old woman came home the box was as she had left it.

When the second year was over, the old woman went away for two days. On the second evening the girl knelt down by the bed and laid her ear against the box, and it seemed to her that something inside was singing very softly. But she got up again and went to her bed by the stove, and when the old woman came home the box was as she had left it.

When the third year was over, the old woman went away for three days. The first day the girl did her work. The second day she sat by the bed and looked at the box. And on the third day she said to herself, "I will open it only the width of a hair, and no one will ever know." So she lifted the lid the width of a hair, and out of it flew a little brown lark, which went once round the room and out through the chimney, singing,

"The box was mine, the song was thine;
Now the song is mine, and the box is thine."

The girl was frightened and called after it, but no sound came out of her mouth. She called again, and again there was nothing; for it was her own voice that had lain in the box, and the old woman had been keeping it for her until she was old enough to be trusted with it.

When the old woman came home she looked at the girl, and looked at the box, and said, "Thou hast opened it." The girl wept and nodded. "Then go home to thy father," said the old woman, "for I have nothing more to give to one who cannot leave a lid shut." And she gave her a loaf and her three years' wages, and the girl went home.

From that day she could not speak, nor sing, nor call the sheep. And every spring, when the larks went up over her father's fields, she stood still and listened; for one of them was singing with her voice, and it never came down again.""",
),
dict(
    id="N002",
    status="approved",
    prompt_type="story_request",
    prompt="Tell me a tale about a greedy miller.",
    title="The Miller's Handful",
    moral_rules=["GE", "CR"],
    tone="dark",
    darkness=3,
    tale="""There was once a miller who had a mill by a swift stream, and the whole valley brought its corn to him to be ground. For every sack he ground he took one handful for his toll, as was the custom of the country. But he was greedy, and when the farmer looked away he took a second handful, and when the widow looked away he took a third, and from the beggar's little bag he took a handful too, though the beggar had gleaned it ear by ear in the stubble.

One evening, when the wheel had stopped and the miller was counting his sacks, a little grey man came to the door with a sack on his back no bigger than a cat.

"Miller," said he, "grind me this, and take thy toll."

The miller poured it into the hopper, and it was such fine yellow corn as he had never seen, and when it was ground the flour was as white as snow. He took his handful, and when the little man looked away he took a second, and a third, and then so many that only a small heap was left at the bottom of the sack.

The little man looked into his sack and said, "Thou hast taken one handful that was thine, and many that were mine. Keep them, then, and keep all the others thou hast taken in thy life." And he went out into the dark.

That night the miller woke, for the wheel was turning, though he had shut the sluice. He went down with a light, and the millstones were grinding, and there was nothing between them. And out of the stones a voice said,

"A handful from the farmer,
A handful from the wife,
A handful from the beggar,
Grind them all thy life."

He threw the lever, but the stones would not stop. He threw water on them, but they ground on. In the morning there was a heap of flour on the floor as high as his knee, and the next morning as high as his waist, and the next as high as his chest; and it came from nothing but the handfuls he had stolen, for there were a great many of them.

His wife said, "Give it back to those it belongs to." But he would not; he sold it, and went on taking from the sacks of others. And the more he sold, the more the stones ground, until the flour filled the mill to the rafters and pushed out at the windows, and the people of the valley said that it was snowing in the mill in the middle of summer.

At last, on the third night, he went down to the stones with an axe to break them. But the flour was so deep that he sank into it up to his chin, and the stones caught him by the coat and drew him in, and ground him as fine as the rest. In the morning the mill stood still. His wife opened the door, and the wind blew the flour out over the fields, and that was the last of the miller.

The new miller who came after him took one handful from each sack, and no more, and the wheel never turned at night again.""",
),
dict(
    id="N003",
    status="approved",
    prompt_type="dilemma",
    prompt="Someone at work keeps taking credit for what I do. What happens to people like that?",
    title="The Clockmaker's Two Apprentices",
    moral_rules=["CR", "HW"],
    tone="cautionary",
    darkness=2,
    tale="""There was once a clockmaker in a great town who had two apprentices. The one was quiet and worked from morning till night, and the other talked so well that whoever listened to him believed he had done everything himself.

Now the King let it be proclaimed that whoever could make him a clock that never lost a minute should be master of all the clockmakers in the kingdom, and have a house beside the palace. The quiet apprentice sat down at his bench, and for three months he filed and fitted, and put into the clock all the patience he had; and when it was done it went so truly that the sun itself might have been set by it.

The talking apprentice saw it and said, "Brother, thou art tired. I will carry it to the palace for thee, and tell the King whose work it is." The quiet one thanked him and gave it into his hands. But when the talker came before the King he said, "Lord King, I have worked three months on this clock, and my fellow did nothing but sweep the shop." And the King believed him, for he spoke so well, and made him master of the clockmakers, and gave him the house beside the palace.

The quiet apprentice heard of it and said nothing, for he thought, "Who would believe me?"

But the clock was hung in the great hall, and when it struck the first hour, it said, "One for the hand that made me." When it struck the second, it said, "Two for the tongue that sold me." And when it struck the third, it said, "Three for the King who did not ask." The King grew uneasy, but the new master said, "That is a whim of the wheels, Lord King; I put it in for a jest."

The next day the clock said the same, and the court began to whisper. And on the third day the King sent for both apprentices and said to the master, "Open the clock, and show me how it is made." The talker opened the case and looked in, and did not know one wheel from another, and his hands shook so that he dropped the key. Then the quiet apprentice stepped forward and named every wheel and every spring, and showed where he had filed each one; and the King saw who had made the clock.

"What does a man deserve," said the King to the false master, "who sells another's work as his own, and lies to his King?"

The talker thought it was the other who was being judged, and answered, "He should be shut up in the clock-tower and made to strike the hours with his own hands for as long as he lives."

"Thou hast pronounced thine own sentence," said the King. And so it was done. The talker was shut in the tower, and struck every hour by hand, day and night, and never slept longer than the time between one hour and the next; and whenever he struck one wrong, he was flogged in the market-place. But the quiet apprentice became master of all the clockmakers, and lived in the house beside the palace, and his clocks are going still.""",
),
dict(
    id="N004",
    status="approved",
    prompt_type="constrained_request",
    prompt="Tell me a short one with a talking fox, where the youngest son loses.",
    title="The Fox's Hen",
    moral_rules=["PB", "HW"],
    tone="cautionary",
    darkness=1,
    tale="""There was once a farmer who had three sons, and the youngest was the cleverest of them, and knew it. One day the three were cutting wood, and a fox came limping out of the thicket with a thorn in his foot.

"Who will pull out my thorn?" said the fox. "Whoever does it shall have a wish from me; but he must bring me a hen on the first day of every month for as long as I live."

The eldest said, "I will not feed a fox," and went on cutting. The second said, "A hen a month is too dear," and went on cutting. But the youngest thought, "A wish is worth more than a few hens, and a fox does not live long." So he pulled out the thorn and gave his promise.

"What dost thou wish for?" said the fox.

"I wish to be the cleverest man in the kingdom," said the youngest.

"That thou art already, in thine own eyes," said the fox, "but it shall be so in the eyes of others too." And from that day everyone who heard the youngest son speak thought him wiser than the judge and the schoolmaster put together, and he grew rich by giving counsel.

The first month he brought the fox a hen, and the second month a thin one, and the third month he thought, "A man as clever as I need not keep a bargain with a fox." So he brought nothing.

That night the fox came to his door and said, "Where is my hen?"

"Be off," said the youngest son. "Thou art only a fox, and I am the cleverest man in the kingdom."

"Then I will take back my wish," said the fox, "and something more for the waiting." And he ran three times round the house and was gone.

The next morning the youngest son went out to give his counsel, and everything he said came out the wrong way about. When he meant to say "sow," he said "burn," and when he meant to say "buy," he said "sell," and the people who followed his advice lost their corn and their cows, and came after him with sticks. So he ran out of the kingdom, and came home years later as poor as a field-mouse; and his two brothers, who had never done anything clever in their lives, gave him a bed in the woodshed.

And on the first day of every month, when the fox goes past the woodshed, he laughs.""",
),
]
