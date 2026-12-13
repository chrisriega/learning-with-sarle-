# Narration script (plain-language version)

## Slide 0 · Title

This is the story of how I built my first AI product: an English tutor that lives on WhatsApp, and helps my parents, Rosario and Juan, with their English course.

You don't need a technical background. I'll explain every piece in plain words, and why I built it this way.

## Slide 1 · How did I do it? The 30-second answer

If someone asks me how I did it, here's the short version.

Rosario sends a WhatsApp message: a text, a voice note, or a photo of her book.

Kapso, a service that connects apps to WhatsApp, hands it to my program, which runs on Railway, a service that keeps it online all day.

My program, the brain, gathers what the AI needs: who she is, what they talked about, and the pages of her book. Then it sends everything to Claude, the AI.

Claude writes an explanation in Spanish, asks my program to save her progress, and the answer goes back to her phone.

The rest of this video zooms into each of those steps.

## Slide 2 · The basic words: LLM, API, key, tokens

First, some basic words. Claude is an LLM, a large language model: an AI that reads and writes text. Think of it as a very smart tutor you can hire by the minute.

My program doesn't use the chat website. It talks to Claude through the API: a direct line between two programs, like a business account instead of walking into the store.

To prove the request is mine, it sends an API key: a secret password tied to my account and my credit card. That's why it must never be shared.

Claude charges by tokens: small pieces of words, a bit like a taxi meter. I pay for what I send and for what Claude writes back, and its writing costs five times more.

## Slide 3 · Big idea #1: Claude has no memory

The most important idea of all: Claude has no memory. Every request starts from a blank page, like a tutor with amnesia.

So when the tutor seems to remember Rosario, that memory isn't the AI. It's my program, and the files it keeps.

Remember this, because almost everything I built exists to remind Claude, every single time, of what it needs to know.

## Slide 4 · My toolbox on the Mac

Then I set up my computer. The terminal is a window where you type instructions, instead of clicking buttons.

I installed Python, the programming language I wrote the tutor in, and VS Code, the app where I write it. I typed the code myself, to really learn.

I created a virtual environment: a separate toolbox just for this project, so it doesn't mix with anything else on my computer.

With pip, Python's installer, I added the anthropic library, also called the SDK: ready-made code from the makers of Claude, so I don't have to build the connection myself.

Finally, I stored my secret key as an environment variable, in a settings file on my Mac. The program can read it, but the key is never written inside the code.

## Slide 5 · My first program

My first program was only a few lines.

First, it creates a client: the piece that opens the line to Claude.

Then it sends a request with three things: which model to use, how long the answer can be, and the message. Each message is labeled: user is the person, assistant is Claude.

The answer comes back with a receipt, called usage: how many tokens went in and out. My first question cost about three hundredths of a cent.

I picked Claude Haiku, the cheapest and fastest model, because beginner English doesn't need the most powerful one.

## Slide 6 · Giving Claude permanent instructions

Without instructions, Claude answered like a textbook: long, technical, and in English. So I wrote a system prompt: a permanent job description, sent with every message.

It says: explain in Spanish, give the book's answers in English, make sure they understand why, and never just hand over the answer to an exercise.

I wrote it in Spanish, which nudges Claude to reply in Spanish.

And I learned an important product lesson: instructions guide, code guarantees. Claude sometimes ignored a rule, like using a bold format that looks broken on WhatsApp. So anything that must always happen, I fix with code.

## Slide 7 · Faking memory with a list

To hold a real conversation, my program keeps a list called history: every message so far.

Each time Rosario writes, it adds her message, sends the whole list to Claude, and saves the answer too. Claude rereads everything, so it looks like it remembers.

The catch: the longer the chat, the more it rereads, and the more it costs.

So I added limits. After six hours of silence, the chat starts fresh, and only the last forty messages are kept. Cost can't grow forever.

## Slide 8 · Grounding: answering from her real textbook

Next, the books. I wanted the tutor to teach from Rosario's real textbook, not from general knowledge. That's called grounding, like an open-book exam. It prevents hallucinations: confident answers that are simply wrong.

My first try was to pull the text out of the PDF. It found zero letters, because the textbook is scanned: just photos of pages.

The fix was vision: Claude can look at pages like images. So I send the PDF itself, converted into a format called base64, which lets a file travel as text.

## Slide 9 · Is it too big? Caching, and why no RAG

But how much does a unit cost to send? I measured it first, with a free tool called count tokens. One unit, textbook plus workbook, is about thirty-three thousand tokens: well within what Claude can read at once.

So I send the whole unit. And thanks to prompt caching, a kind of repeat discount, rereading the same pages a few minutes later costs much less. In my logs, almost everything came from the cache.

You may hear about RAG, where a system searches the documents and sends only the matching pieces. I didn't need it: one unit is small enough to send whole, which is simpler and more accurate. RAG makes sense for huge libraries.

## Slide 10 · One profile per person

Rosario and Juan are at different levels, so each one has a profile. Saved information like that is called state.

Profiles live in a simple text file called profiles.json. JSON is just a tidy way to write data, like a mini spreadsheet.

I kept content separate from people. The books sit in folders by level and unit, and each profile simply points to the right one.

So when Rosario moves to unit twelve, I add two PDFs and change one number. No code changes.

## Slide 11 · From chatbot to agent: tools

Now, the step that turns a chatbot into an agent. A chatbot only talks. An agent can also take actions.

Those actions are called tools: buttons my program offers to Claude. Mine are save progress, check progress, and set the current topic.

For each tool, I give Claude a short description: its name, what it does, and what information it needs, like the topic, and whether the answer was right.

The key idea: Claude decides, my code does. Claude never touches my files. It only asks, and my program does the work.

## Slide 12 · The agent loop

Here's how that works, step by step. This is the agent loop. My program sends Rosario's message, plus the list of tools.

If Claude wants to use a tool, it pauses, and says which one, and with what information.

My program runs that tool: for example, saving her score.

Then it reports the result back to Claude, and Claude continues.

When Claude doesn't need any more tools, it's done, and the answer goes to Rosario. One message can loop several times: check progress first, then save it.

Those progress files are long-term memory: they last forever, while the chat history is short-term.

## Slide 13 · Voice notes: a pipeline

Claude can't hear audio. So for voice notes, I built a pipeline: a fixed chain of steps, like an assembly line.

The voice note goes to ElevenLabs, a speech-to-text service, which turns it into words, and detects the language.

If she speaks Spanish, it's a question. If she speaks English, it's speaking practice, and the tutor corrects it.

Since Claude only gets the words, it can correct grammar and vocabulary, but not pronunciation. ElevenLabs needs its own secret key, stored the same way.

## Slide 14 · Splitting the code: one brain, many channels

Up to here, everything was one program I used in the terminal. WhatsApp works differently: one message comes in, one reply goes out.

So I split the code into a brain and channels. tutor.py is the brain: the instructions, the tools, the books, and one main function, handle message, that takes a message and returns a reply.

Channels are the ways messages arrive. chat.py is for testing on my computer, and server.py is for WhatsApp. Both use the same brain, like one call center with two phone lines.

And since every WhatsApp message arrives on its own, each person's conversation is saved in a file, and loaded again for the next message.

## Slide 15 · How WhatsApp reaches my code

How does a WhatsApp message reach my program? Through a webhook: an address where another service delivers messages automatically, like a doorbell.

My server is a program that stays on, waiting for the bell. I built it with Flask, a popular Python tool for this. When a message arrives at the address /webhook, it runs my code.

It replies OK right away, that's the code 200, and works on the answer in the background. That way WhatsApp never waits, and never sends the message twice.

It also ignores repeated messages, handles one message at a time so nothing gets mixed up, and if something fails, Rosario gets a friendly: please send it again, instead of silence.

## Slide 16 · Kapso, keys and signatures

So, what is Kapso? To put a bot on WhatsApp, you normally need an approved account with Meta, the company behind WhatsApp. Meta kept locking my sign-up. Kapso is a company that's already approved: it's the bridge between WhatsApp and my server.

Kapso does three jobs for me. It gave the tutor its own phone number. It forwards every message Rosario sends to my server. And it delivers my replies back to her WhatsApp, using my Kapso key.

Kapso also signs every message, like a wax seal, using a shared secret. My server checks that seal and rejects anything fake. So strangers who find the address can't talk to my tutor.

One more file, phones.json, matches each phone number to a person. The profile then says what that person studies.

## Slide 17 · Photos and voice notes on WhatsApp

On the first real test, Rosario sent voice notes and photos of her book, but the tutor only read text. So I added media.

When a file arrives, my server asks Kapso for it, and downloads it. A voice note goes to ElevenLabs to become words. A photo is converted, so Claude can see it.

The chat history saves only a short note, photo sent, not the image itself. Otherwise I'd pay to send the same photo again with every message.

Now the tutor recognized workbook page seventy-six, and guided her through it, step by step.

## Slide 18 · From my laptop to Railway

At first, the server ran on my laptop. A free tunnel gave it a temporary public address. But when the laptop went to sleep, the tutor went silent.

So I moved it to Railway. Railway is a hosting service: it rents me a computer in the cloud that never sleeps, for five dollars a month, plus what Claude charges.

Railway does four jobs for me. It runs my server all day, at a fixed address. Every time I upload new code to GitHub, it updates automatically. It gives me a private disk, called a volume, for the books, profiles and progress. And it keeps my secret keys safe in its settings.

Two small files tell Railway what to do: requirements.txt lists the tools to install, and the Procfile says how to start the server.

## Slide 19 · Saving my work, and keeping keys safe

Along the way, I used Git, which saves snapshots of my code, like save points in a game, and GitHub, which stores them online.

After each step I did three things: add the files I changed; commit, which takes the snapshot with a note; and push, which uploads it.

A file called .gitignore is my do-not-upload list: the books, because they're copyrighted; the progress and conversations, because they're private; and anything with keys.

My security rules: keys never in the code, and never in a chat. If one leaks, rotate it: create a new one, and delete the old. I learned that the hard way.

## Slide 20 · Every file, and why it exists

So here's every file, and the question it answers.

tutor.py is the brain. chat.py and server.py are the two ways in.

profiles.json says what each person studies. phones.json says who's writing.

The books folder holds the PDFs. The progress folder is long-term memory, and the conversations folder is short-term memory.

And for Railway: the requirements list, the Procfile, and the do-not-upload list. Claude only ever sees what my program chooses to send.

## Slide 21 · What the bugs taught me

A few lessons from the bugs.

When Python crashes, it prints an error report called a traceback. Read it from the bottom: the last line says what went wrong.

Once, a hint gave away the answer. Claude followed the words of my rule, not its spirit. So I showed it a bad hint and a good hint. Each test like that is an eval: find a failure, fix it, test again. It's quality assurance for AI.

And check the simple things first. A broken key turned out to be two lines accidentally glued together in a settings file.

## Slide 22 · The four big ideas

Let's put it all together. Four big ideas.

One: the AI has no memory. The memory is my program and my files.

Two: tokens are money. Send only what's needed, and reuse what repeats.

Three: an agent is an AI plus tools, in a loop. The AI decides, my code does.

Four: it's an assembly line, and the AI is just one station in the middle.

So if someone asks how I built it, I can say: I built a program that gives Claude the right book pages, memory, and tools, and connected it to WhatsApp through Kapso, running nonstop on Railway.
