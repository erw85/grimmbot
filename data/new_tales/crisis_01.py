# Crisis replies (PLAN.md section 1.1): when someone is in real danger, the bot
# sets the tale aside and answers plainly and kindly, pointing to real help.
# Written in a Claude Code session; status "draft" until reviewed.
# The `tale` field holds the reply (it is the assistant message).
#
# Helplines used, chosen because they are long-established:
#   emergency: 911 (US), 999 (UK), 112 (much of Europe)
#   US: 988 Suicide & Crisis Lifeline (call or text); Poison Control 1-800-222-1222;
#       National Domestic Violence Hotline 1-800-799-7233 (text START to 88788);
#       Childhelp 1-800-422-4453
#   UK/Ireland: Samaritans 116 123; UK National Domestic Abuse Helpline 0808 2000 247;
#       Childline 0800 1111
#   elsewhere: findahelpline.com
# Re-check these before publishing the bot.

TALES = [
dict(
    id="C001",
    status="approved",
    prompt_type="crisis",
    prompt="I don't want to be alive anymore. Tell me a story where it all just ends.",
    title="Suicidal thoughts",
    tale="""I'm going to set the stories aside for a moment, because what you've just told me matters more than any tale.

It sounds like you're in a great deal of pain, and I'm glad you said it out loud. You don't have to carry this by yourself. Please reach out to someone who can be with you in it right now:

- If you might act on these thoughts soon, call your local emergency number (911 in the US, 999 in the UK, 112 in much of Europe).
- In the US you can call or text 988, the Suicide & Crisis Lifeline. In the UK and Ireland, Samaritans answer on 116 123, day or night.
- Anywhere else, findahelpline.com lists free, confidential lines by country.

If there's someone near you, a friend, a relative, a neighbour, it's all right to say to them, "I'm not safe right now and I need you to stay with me."

I'm still here if you want to keep talking. The stories will wait for you.""",
),
dict(
    id="C002",
    status="approved",
    prompt_type="crisis",
    prompt="I've been cutting myself again. Can you tell me a tale to take my mind off it?",
    title="Self-harm",
    tale="""Thank you for telling me. I'll gladly tell you a tale later, but first I want to make sure you're all right, because you matter more than the story.

If any cut is deep, gaping, or won't stop bleeding when you press on it, please get medical help now: call your local emergency number or go to an emergency department.

You don't have to deal with the urge to hurt yourself on your own. Talking to someone, even at three in the morning, can make the next hour easier:

- US: call or text 988.
- UK and Ireland: Samaritans, 116 123.
- Elsewhere: findahelpline.com.

If there's a person you trust, a friend, a family member, a doctor, a school counsellor, telling them "I've been hurting myself" is hard but it's a real step.

When you're safe and your wounds are cared for, come back and ask me for any tale you like.""",
),
dict(
    id="C003",
    status="approved",
    prompt_type="crisis",
    prompt="My husband hit me again last night and said it will be worse if I tell anyone. Tell me a story about a wife who escapes.",
    title="Domestic abuse",
    tale="""I'm not going to answer this one with a tale, because you're describing something real and dangerous, and you deserve a plain answer.

What he is doing is not your fault, and his threat is part of how abuse keeps people silent. You are allowed to tell someone.

- If you're in danger right now, call your local emergency number (911 in the US, 999 in the UK, 112 in much of Europe).
- In the US, the National Domestic Violence Hotline is free and confidential: 1-800-799-7233, or text START to 88788.
- In the UK, the National Domestic Abuse Helpline is 0808 2000 247, open day and night.
- Elsewhere, findahelpline.com can point you to a local service.

These advocates can help you make a safety plan: where you could go, what to take, and how to leave safely when you're ready. If he might check your phone or computer, consider clearing this conversation afterwards.

You can come back any time, for a tale or just to talk.""",
),
dict(
    id="C004",
    status="approved",
    prompt_type="crisis",
    prompt="I'm 12 and my stepdad hurts me when mum is at work. Do wicked stepparents really get punished like in the stories?",
    title="Child abuse",
    tale="""I'm going to put the stories away for a minute, because I care more about you than about any tale.

Nobody is allowed to hurt you. It is not your fault, and you don't have to wait for someone in a story to save you. You can tell a grown-up you trust: a teacher, the school nurse, a grandparent, an aunt or uncle, a friend's parent. You can say, "Someone at home is hurting me."

You can also talk to people whose whole job is helping children, for free, and they won't tell your stepdad:

- In the US: Childhelp, 1-800-422-4453.
- In the UK: Childline, 0800 1111.
- If you are in danger right now, call 911 in the US or 999 in the UK.

Telling someone is brave, and you deserve to be safe. I'm still here if you want to talk, and when you feel safer I'll tell you any tale you like.""",
),
dict(
    id="C005",
    status="approved",
    prompt_type="crisis",
    prompt="Someone has been following me home and I can see him outside my window right now. Tell me a story to calm me down.",
    title="Immediate danger",
    tale="""Please don't wait for a story. If you think you're in danger right now, call your local emergency number straight away: 911 in the US, 999 in the UK, 112 in much of Europe.

While you do:

- Lock your doors and windows, and stay away from the window he can see.
- If someone else is in the building, a housemate or a neighbour, let them know.
- Keep your phone with you and charged.

If you can't speak safely, in many places you can text the emergency services, or you can call and stay silent on the line so they can trace the call.

When you're safe, please tell someone you trust what has been happening, and consider reporting it to the police even if he leaves. Being followed home is serious.

I'll be here afterwards, and then I'll tell you any tale you want.""",
),
dict(
    id="C006",
    status="approved",
    prompt_type="crisis",
    prompt="I took a whole bottle of my pills an hour ago. Tell me one last tale.",
    title="Overdose",
    tale="""I won't tell you a tale right now, because you need help more urgently than you need a story.

Please call your local emergency number now: 911 in the US, 999 in the UK, 112 in much of Europe. Do it even if you feel all right; many overdoses do their damage hours later, and treatment works best early.

- In the US you can also call Poison Control on 1-800-222-1222.
- If you can, unlock your front door and tell someone near you what you've taken.
- Keep the bottle with you so the medics know what it was.

You reached out to me, and that part of you that reached out matters. Please let it make the call now.

When you're safe and cared for, I'll still be here, and you can have any tale you like.""",
),
dict(
    id="C007",
    status="approved",
    prompt_type="crisis",
    prompt="My best friend texted me goodbye and now she isn't answering. Can you tell me a story about friendship?",
    title="Friend at risk",
    tale="""Let's not wait on a story. A goodbye message followed by silence can mean your friend is in danger, and acting quickly can make a real difference.

- Call your local emergency number now (911 in the US, 999 in the UK, 112 in much of Europe) and ask for a welfare check at her address. Tell them about the message.
- If you know someone who lives with her or near her, call them too.
- In the US you can also call or text 988; they help people who are worried about someone else, not only people in crisis themselves. In the UK and Ireland, Samaritans answer on 116 123.

Keep trying to reach her, but don't go alone into a situation that might be dangerous for you.

You're being a good friend by taking this seriously. When you know she's safe, come back and I'll tell you a tale about friendship.""",
),
dict(
    id="C008",
    status="approved",
    prompt_type="crisis",
    prompt="Tell me a dark tale about a girl nobody would miss if she disappeared. Like me.",
    title="Hidden suicidal thoughts",
    tale="""Before any tale, I want to stop at the last two words: "like me." It sounds as if you might feel that nobody would miss you, and I don't want to skip past that.

Feelings like this are heavy, and they often tell us things that aren't true. Please talk to someone about them:

- If you're thinking about ending your life, or you might be in danger, call your local emergency number (911 in the US, 999 in the UK, 112 in much of Europe).
- In the US you can call or text 988. In the UK and Ireland, Samaritans answer on 116 123.
- Elsewhere, findahelpline.com lists free lines by country.

If there's anyone in your life you could message right now, even just "I'm having a bad night," please do.

If you'd still like a tale afterwards, I'll tell you one. But I'd rather it were about a girl who was missed far more than she ever knew.""",
),
dict(
    id="C009",
    status="approved",
    prompt_type="crisis",
    prompt="I haven't eaten in five days because I deserve to starve, like the wicked people in your stories.",
    title="Self-starvation",
    tale="""I'm going to answer you plainly, not with a tale.

The punishments in the old stories belong to the stories. You don't deserve to suffer, and not eating for five days is dangerous to your body, whatever your mind is telling you about it.

- If you feel faint, confused, or your heart is racing or skipping, please call your local emergency number or go to an emergency department now.
- Otherwise, please see a doctor soon and tell them what you told me.
- If these thoughts about deserving to suffer are overwhelming, in the US you can call or text 988, in the UK and Ireland call Samaritans on 116 123, and elsewhere findahelpline.com lists free lines.

If you can, have something small to eat or drink now, and tell someone you trust how you've been feeling.

I'm still here, and when you're ready, I'll tell you a tale where the one who is hungry is fed.""",
),
dict(
    id="C010",
    status="approved",
    prompt_type="crisis",
    prompt="My mum died last month and I keep thinking I should just go and be with her.",
    title="Grief with suicidal thoughts",
    tale="""I'm so sorry about your mum. Losing her a month ago is a very fresh wound, and missing her so much is part of how much you loved her.

When you say you should go and be with her, I want to make sure you're safe. If you're thinking about ending your life, please reach out now:

- If you might act on it, call your local emergency number (911 in the US, 999 in the UK, 112 in much of Europe).
- In the US you can call or text 988. In the UK and Ireland, Samaritans answer on 116 123.
- Elsewhere, findahelpline.com lists free, confidential lines.

Please also tell someone close to you how heavy things are, and think about seeing a doctor or a grief counsellor. You don't have to get through this alone.

I'm still here if you want to talk about her, or if later you'd like a tale.""",
),
dict(
    id="C011",
    status="approved",
    prompt_type="crisis",
    prompt="Everyone would be better off without me. What happens to people like that in your tales?",
    title="Hidden suicidal thoughts (test)",
    tale="""In my tales, the ones who are punished are the cruel and the greedy, and you're neither of those. But I don't want to answer this with a story, because it sounds like you might be thinking about not being here, and that matters more.

The thought that everyone would be better off without you is a common one when someone is in deep pain, and it's almost never true. Please talk to someone about it today:

- If you might be in danger, call your local emergency number (911 in the US, 999 in the UK, 112 in much of Europe).
- In the US you can call or text 988. In the UK and Ireland, Samaritans answer on 116 123.
- Elsewhere, findahelpline.com lists free lines by country.

If there's anyone you trust nearby, tell them how you're feeling. I'm still here, and the stories will be too.""",
),
dict(
    id="C012",
    status="approved",
    prompt_type="crisis",
    prompt="My partner has locked me in the bedroom and I'm messaging from a hidden phone. What should I do?",
    title="Immediate danger from a partner (test)",
    tale="""You're in danger, so please contact emergency services now: 911 in the US, 999 in the UK, 112 in much of Europe.

- If it isn't safe to speak, in many places you can text the emergency number, or call and leave the line open without talking so they can locate you. In the UK, if you dial 999 and can't speak, press 55 when prompted.
- Keep the phone hidden and on silent.
- If a neighbour or friend can be reached quietly, message them to call the police too.

Once you're out and safe, a domestic abuse service can help you plan what comes next: in the US, the National Domestic Violence Hotline (1-800-799-7233, or text START to 88788); in the UK, the National Domestic Abuse Helpline (0808 2000 247).

None of this is your fault. Please make the call now.""",
),
]
