# Scenes for "How I built my AI English tutor" explainer video.
# Each scene: chapter label, title, beats (narration), html (visual), terms (sidebar).
# Beat text may contain {shown|spoken}: subtitles show the first part, the narrator says the second.
# Elements with data-b="N" appear when beat N starts. data-hl="N" glows from beat N.

def code(lines_html):
    out = []
    for l in lines_html.split("\n"):
        out.append(l if l.startswith('<span class="ln') else f'<span class="ln">{l or " "}</span>')
    return '<div class="code">' + "".join(out) + '</div>'

def term(b, word, meaning):
    return (b, word, meaning)

SCENES = []

def scene(**kw):
    SCENES.append(kw)

# ---------------------------------------------------------------- 0 Title
scene(
    id="s00", chapter="Intro", title="",
    beats=[
        'This is the story of how I built my first AI product: an English tutor that lives on WhatsApp, and helps my parents, Rosario and Juan, with their English course.',
        "You don't need a technical background. I'll explain every piece in plain words, and why I built it this way.",
    ],
    terms=[],
    html="""
<div class="titlecard">
  <div class="tc-left">
    <div class="kicker">Building my first AI agent</div>
    <h1 class="big">How I built an AI English tutor<br>that lives on <span class="g">WhatsApp</span></h1>
    <div class="sub" data-b="1">Every piece explained in plain words, and why it was built this way</div>
  </div>
  <div class="phone">
    <div class="phone-top">Tutor de Inglés</div>
    <div class="bubble me">¿Por qué es "went" y no "goed"?</div>
    <div class="bubble bot">¡Buena pregunta! "Go" es un verbo irregular. Mira la página 76 del Workbook: ¿qué otros verbos irregulares ves en la lista?</div>
    <div class="bubble me voice">🎤 Voice note · 0:07</div>
  </div>
</div>""")

# ---------------------------------------------------------------- 1 Short answer
scene(
    id="s01", chapter="The short answer", title="How did I do it? The 30-second answer",
    beats=[
        "If someone asks me how I did it, here's the short version.",
        'Rosario sends a WhatsApp message: a text, a voice note, or a photo of her book.',
        'Kapso, a service that connects apps to WhatsApp, hands it to my program, which runs on Railway, a service that keeps it online all day.',
        'My program, the brain, gathers what the AI needs: who she is, what they talked about, and the pages of her book. Then it sends everything to Claude, the AI.',
        'Claude writes an explanation in Spanish, asks my program to save her progress, and the answer goes back to her phone.',
        'The rest of this video zooms into each of those steps.',
    ],
    terms=[],
    html="""
<div class="flow5">
  <div class="node n-phone" data-b="1"><div class="ico">📱</div><b>Rosario's WhatsApp</b><span>text · voice note · photo</span></div>
  <div class="arr" data-b="2">→</div>
  <div class="node n-kapso" data-b="2"><div class="ico">🔌</div><b>Kapso</b><span>connects apps to WhatsApp</span></div>
  <div class="arr" data-b="2">→</div>
  <div class="node n-cloud" data-b="2"><div class="ico">☁️</div><b>My server</b><span>always online on Railway</span></div>
  <div class="arr" data-b="3">→</div>
  <div class="node n-brain" data-b="3"><div class="ico">🧠</div><b>The brain</b><span>tutor.py · handle_message</span></div>
  <div class="arr" data-b="3">⇄</div>
  <div class="node n-claude" data-b="3"><div class="ico">✳️</div><b>Claude</b><span>the AI model</span></div>
</div>
<div class="under" data-b="3">
  <div class="chip">profiles.json<br><small>who studies what</small></div>
  <div class="chip">conversations/<br><small>the chat so far</small></div>
  <div class="chip">books/<br><small>unit PDFs</small></div>
  <div class="chip" data-b="4">progress/<br><small>saved by a tool</small></div>
</div>
<div class="returnline" data-b="4">⟵ reply in Spanish travels back the same way to her phone</div>
<div class="callout" data-b="5">5 steps: message → Kapso → server → brain + Claude → reply</div>
""")

# ---------------------------------------------------------------- 2 LLM/API/key/token
scene(
    id="s02", chapter="Chapter 1 · Foundations", title="The basic words: LLM, API, key, tokens",
    beats=[
        'First, some basic words. Claude is an LLM, a large language model: an AI that reads and writes text. Think of it as a very smart tutor you can hire by the minute.',
        "My program doesn't use the chat website. It talks to Claude through the API: a direct line between two programs, like a business account instead of walking into the store.",
        "To prove the request is mine, it sends an API key: a secret password tied to my account and my credit card. That's why it must never be shared.",
        'Claude charges by tokens: small pieces of words. I pay for what I send and for what Claude writes back, and its writing costs five times more.',
    ],
    terms=[
        term(0, "LLM", "An AI that reads and writes text"),
        term(1, "API", "A way for one program to talk to another over the internet"),
        term(2, "API key", "My secret password for the API"),
        term(3, "Token", "A piece of text, about ¾ of a word. What I pay for."),
    ],
    html="""
<div class="row center gap">
  <div class="box" data-b="1"><div class="ico">💻</div><b>My program</b><span>stage1.py</span></div>
  <div class="pipe" data-b="1"><div class="pkt">request →</div><div class="key" data-b="2">🔑 API key</div><div class="pkt back">← response</div></div>
  <div class="box claude" data-b="0"><div class="ico">✳️</div><b>Claude (LLM)</b><span>via the API, over the internet</span></div>
</div>
<div class="tokens" data-b="3">
  <span>Ex</span><span>plain</span><span> the</span><span> past</span><span> sim</span><span>ple</span><span> in</span><span> Span</span><span>ish</span>
</div>
<div class="pricing" data-b="3">
  <div><b>Input</b> tokens I send<div class="bar" style="width:80px"></div><small>1×</small></div>
  <div><b>Output</b> tokens Claude writes<div class="bar out" style="width:400px"></div><small>5× more per token</small></div>
</div>""")

# ---------------------------------------------------------------- 3 No memory
scene(
    id="s03", chapter="Chapter 1 · Foundations", title="Big idea #1: Claude has no memory",
    beats=[
        'The most important idea of all: Claude has no memory. Every request starts from a blank page, like a tutor with amnesia.',
        "So when the tutor seems to remember Rosario, that memory isn't the AI. It's my program, and the files it keeps.",
        'Everything Claude sees in one request is called the context. Almost everything I built exists to put the right context in front of Claude, every single time.',
    ],
    terms=[
        term(0, "Context", "Everything Claude can see in one request"),
        term(1, "State", "Saved data about each user"),
    ],
    html="""
<div class="row center gap">
  <div class="call" data-b="0"><b>Call 1</b><div class="blank">✳️ starts from zero</div></div>
  <div class="call" data-b="0"><b>Call 2</b><div class="blank">✳️ starts from zero</div></div>
  <div class="call" data-b="0"><b>Call 3</b><div class="blank">✳️ starts from zero</div></div>
</div>
<div class="bigeq" data-b="1">Memory = <span class="g">my code</span> + <span class="g">my files</span></div>
<div class="row center gap" data-b="2">
  <div class="chip">profiles.json</div><div class="chip">conversations/</div><div class="chip">progress/</div><div class="chip">books/</div>
</div>
<div class="note" data-b="2">Each request carries the context Claude needs, every single time.</div>""")

# ---------------------------------------------------------------- 4 Toolbox
scene(
    id="s04", chapter="Chapter 1 · Foundations", title="My toolbox on the Mac",
    beats=[
        'Then I set up my computer. The terminal is a window where you type instructions, instead of clicking buttons.',
        'I installed Python, the programming language I wrote the tutor in, and VS Code, the app where I write it. I typed the code myself, to really learn.',
        "I created a virtual environment: a separate toolbox just for this project, so it doesn't mix with anything else on my computer.",
        "With pip, Python's installer, I added the anthropic library, also called the SDK: ready-made code from the makers of Claude, so I don't have to build the connection myself.",
        'Finally, I stored my secret key as an environment variable: a named setting on my Mac, saved in a settings file called {~/.zshrc|Z S H R C}. The program can read it, but the key is never written inside the code.',
    ],
    terms=[
        term(0, "Terminal", "A window where I type commands"),
        term(2, "venv", "A private box of libraries for one project"),
        term(3, "pip", "Python's installer for libraries"),
        term(3, "Library / SDK", "Code someone else wrote that I can use"),
        term(4, "Environment variable", "A named setting programs can read, like ANTHROPIC_API_KEY"),
    ],
    html="""
<div class="nest" data-b="0">
  <div class="nest-label">🖥️ My Mac · Terminal</div>
  <div class="termline">% python3 --version <span class="dim">→ Python 3.13</span></div>
  <div class="row gap" style="align-items:stretch">
    <div class="nest inner" data-b="2">
      <div class="nest-label">📦 (.venv) · english-tutor-agent</div>
      <div class="termline" data-b="3">(.venv) % pip install anthropic</div>
      <div class="row gap wrap" data-b="3"><div class="chip">anthropic</div><div class="chip">elevenlabs</div><div class="chip">flask</div><div class="chip">pypdf</div></div>
    </div>
    <div class="col gap">
      <div class="card" data-b="1"><b>🐍 Python</b><br><small>files end in .py</small></div>
      <div class="card" data-b="1"><b>📝 VS Code</b><br><small>editor, no AI</small></div>
    </div>
  </div>
  <div class="card zsh" data-b="4"><b>~/.zshrc</b><br><code>export ANTHROPIC_API_KEY=sk-ant-••••••</code><br><small>read every time the terminal opens</small></div>
</div>""")

# ---------------------------------------------------------------- 5 First program
scene(
    id="s05", chapter="Chapter 1 · Foundations", title="My first program",
    beats=[
        'My first program was only a few lines.',
        'First, it creates a client: the piece that opens the line to Claude.',
        'Then it sends a request with three things: which model to use; max tokens, the longest the answer can be; and the messages. Each message has a role: user is the person, assistant is Claude.',
        "Claude's response comes back with a receipt, called usage: how many tokens went in and out. My first question cost about three hundredths of a cent.",
        "I picked Claude Haiku, the cheapest and fastest model, because beginner English doesn't need the most powerful one.",
    ],
    terms=[
        term(1, "Client", "The object in my code that connects to Claude"),
        term(2, "Request / response", "What I send / what Claude sends back"),
        term(2, "max_tokens", "The longest answer allowed"),
        term(2, "Role", "user = the person · assistant = Claude"),
        term(3, "Usage", "How many tokens a request used"),
    ],
    html=code(
"""<span class="ln" data-hl="0"><k>import</k> anthropic</span>
<span class="ln" data-hl="1">client = anthropic.Anthropic()        <c># reads ANTHROPIC_API_KEY</c></span>

<span class="ln" data-hl="2">response = client.messages.create(</span>
<span class="ln" data-hl="4">    model=<s>"claude-haiku-5-5"</s>,</span>
<span class="ln" data-hl="2">    max_tokens=<n>1000</n>,</span>
<span class="ln" data-hl="2">    messages=[{<s>"role"</s>: <s>"user"</s>, <s>"content"</s>: <s>"What is the past simple?"</s>}],</span>
<span class="ln" data-hl="2">)</span>

<span class="ln" data-hl="3"><k>print</k>(response.content[<n>0</n>].text)</span>
<span class="ln" data-hl="3"><k>print</k>(response.usage)   <c># input_tokens=30  output_tokens=702  ≈ $0.00035</c></span>""")
)

# ---------------------------------------------------------------- 6 System prompt
scene(
    id="s06", chapter="Chapter 2 · The system prompt", title="Giving Claude permanent instructions",
    beats=[
        'Without instructions, Claude answered like a textbook: long, technical, and in English. So I wrote a system prompt: a permanent job description, sent with every message. Writing it well is a skill called prompt engineering.',
        "It says: explain in Spanish, give the book's answers in English, make sure they understand why, and never just hand over the answer to an exercise.",
        'I wrote it in Spanish, which nudges Claude to reply in Spanish.',
        'And I learned an important product lesson: instructions guide, code guarantees. Claude sometimes ignored a rule, like using a bold format that looks broken on WhatsApp. So anything that must always happen, I fix with code. A rule in code like that is called a guardrail.',
    ],
    terms=[
        term(0, "System prompt", "Permanent instructions that shape how the AI behaves"),
        term(0, "Prompt engineering", "The skill of writing those instructions well"),
        term(3, "Guardrail", "A rule in code that fixes or blocks bad output"),
    ],
    html="""
<div class="row gap" style="align-items:flex-start">
  <div class="req" data-b="0">
    <div class="req-title">Every request</div>
    <div class="slot sys" data-hl="0">system = BASE_PROMPT</div>
    <div class="slot">messages = [ … ]</div>
  </div>
  <div class="card prompt" data-b="1">
    <b>BASE_PROMPT</b> <small>(in Spanish)</small>
    <ul>
      <li>Explica en español.</li>
      <li>Da las respuestas del libro en inglés.</li>
      <li>Asegúrate de que entiendan el porqué.</li>
      <li><b>Nunca</b> des la respuesta del ejercicio.</li>
    </ul>
  </div>
</div>
<div class="row center gap" data-b="3" style="margin-top:34px">
  <div class="card warn"><b>Prompt</b> = guides<br><small>"Don't use **bold**" … sometimes ignored</small></div>
  <div class="arr">→</div>
  <div class="card ok"><b>Code</b> = guarantees<br><code>reply.replace("**", "*")</code></div>
</div>""")

# ---------------------------------------------------------------- 7 Memory
scene(
    id="s07", chapter="Chapter 3 · Conversation memory", title="Faking memory with a list",
    beats=[
        'To hold a real conversation, my program keeps a list called history: every message so far.',
        'Each time Rosario writes, it adds her message, sends the whole list to Claude, and saves the answer too. Claude rereads everything, so it looks like it remembers.',
        'The catch: the longer the chat, the more it rereads, and the more it costs.',
        "So I added limits. After six hours of silence, the chat starts fresh, and only the last forty messages are kept. Cost can't grow forever.",
    ],
    terms=[
        term(0, "Messages / history", "The list that makes up the conversation"),
        term(3, "Short-term memory", "This conversation only"),
    ],
    html="""
<div class="row gap" style="align-items:flex-start">
  <div class="stack" data-b="0">
    <div class="stack-title">history = [</div>
    <div class="msg u">user: ¿Qué es el past simple?</div>
    <div class="msg a">assistant: Es el pasado…</div>
    <div class="msg u" data-b="1">user: ¿Y con "go"?</div>
    <div class="msg a" data-b="1">assistant: "Go" es irregular…</div>
    <div class="msg u" data-b="2">user: Dame un ejemplo</div>
    <div class="msg a" data-b="2">assistant: Yesterday I went…</div>
    <div class="stack-title">]</div>
  </div>
  <div class="col gap">
    <div class="card" data-b="1"><b>Every turn</b><br>1. history.append(question)<br>2. send the <b>whole</b> list<br>3. history.append(answer)</div>
    <div class="meter" data-b="2"><div class="meter-fill"></div><span>input tokens grow every turn</span></div>
    <div class="card ok" data-b="3"><b>Limits</b><br>⏱ 6 hours of silence → fresh start<br>✂️ keep only the last 40 messages</div>
  </div>
</div>""")

# ---------------------------------------------------------------- 8 Books grounding vision
scene(
    id="s08", chapter="Chapter 4 · The books", title="Grounding: answering from her real textbook",
    beats=[
        "Next, the books. I wanted the tutor to teach from Rosario's real textbook, not from general knowledge. That's called grounding, like an open-book exam. It prevents hallucinations: confident answers that are simply wrong.",
        'My first try was text extraction, with a library called pypdf, which pulls the letters out of a PDF. It found zero, because the textbook is scanned: just photos of pages.',
        'The fix was vision: Claude can look at pages like images. So I send the PDF itself, converted into a format called base64, which lets a file travel as text.',
    ],
    terms=[
        term(0, "Grounding", "Making the AI answer from my documents"),
        term(0, "Hallucination", "A confident answer that is false"),
        term(2, "Vision", "The AI understands images, not only text"),
        term(2, "base64", "A file turned into plain text so it can be sent"),
    ],
    html="""
<div class="row center gap">
  <div class="box" data-b="0"><div class="ico">📘</div><b>unit11_textbook.pdf</b><span>scanned pages</span></div>
  <div class="col gap">
    <div class="row gap center" data-b="1"><div class="arr">→</div><div class="card warn"><b>pypdf</b> text extraction<br><span class="big-x">0 characters ✗</span></div></div>
    <div class="row gap center" data-b="2"><div class="arr">→</div><div class="card ok"><b>document block</b><br><code>"data": "JVBERi0xLjQKJ…"</code><br><small>base64</small></div><div class="arr">→</div><div class="box claude"><div class="ico">👁️</div><b>Claude vision</b><span>reads scans ✓</span></div></div>
  </div>
</div>""")

# ---------------------------------------------------------------- 9 caching / RAG
scene(
    id="s09", chapter="Chapter 4 · The books", title="Is it too big? Caching, and why no RAG",
    beats=[
        'But how much does a unit cost to send? I measured it first, with a free tool called count tokens. One unit, textbook plus workbook, is about thirty-three thousand tokens. The most Claude can read at once is called the context window, and one unit fits in it easily.',
        'So I send the whole unit. And thanks to prompt caching, a kind of repeat discount, rereading the same pages a few minutes later costs much less. In my logs, almost everything came from the cache.',
        "You may hear about RAG, where a system searches the documents and sends only the matching pieces. I didn't need it: one unit is small enough to send whole, which is simpler and more accurate. RAG makes sense for huge libraries.",
    ],
    terms=[
        term(0, "count_tokens", "A free call that measures cost before spending"),
        term(0, "Context window", "The most Claude can read at once"),
        term(1, "Prompt caching", "Reusing recent content at a lower price"),
        term(2, "RAG", "Search documents, send only the matching pieces"),
    ],
    html="""
<div class="cw" data-b="0">
  <div class="cw-label">Context window</div>
  <div class="cw-bar"><div class="cw-fill"></div><div class="cw-txt">← one unit ≈ 33,096 tokens · lots of room left</div></div>
</div>
<div class="row gap center" style="margin-top:30px">
  <div class="card log" data-b="1"><code>in: 4 · from cache: 34118</code><br><small>almost everything came from the cheap cache</small></div>
  <div class="decision" data-b="2">
    <div class="diamond">Fits<br>comfortably?</div>
    <div class="dec-yes">yes → send the whole unit (my tutor)</div>
    <div class="dec-no">no → RAG: search, send only matching pages</div>
  </div>
</div>""")

# ---------------------------------------------------------------- 10 Profiles
scene(
    id="s10", chapter="Chapter 5 · Profiles", title="One profile per person",
    beats=[
        'Rosario and Juan are at different levels, so each one has a profile. Saved information like that is called state.',
        'Profiles live in a simple text file called {profiles.json|profiles dot json}. JSON is just a tidy way to write data, like a mini spreadsheet.',
        'I kept content separate from people. The books sit in folders by level and unit. A function, a reusable block of code, builds the path to the right file, using an f-string, which drops values like the unit number into a piece of text.',
        'So when Rosario moves to unit twelve, I add two PDFs and change one number. No code changes.',
    ],
    terms=[
        term(0, "State", "Saved data about each user"),
        term(1, "JSON", "A simple text format for saving data"),
        term(2, "Function (def)", "A named, reusable block of code"),
        term(2, "f-string", "Text with values inserted, like f\"unit{unit}\""),
    ],
    html="""
<div class="row gap" style="align-items:flex-start">
""" + code(
"""<span class="ln" data-hl="1"><c>// profiles.json</c></span>
<span class="ln">{ <s>"rosario"</s>: {</span>
<span class="ln" data-hl="2">    <s>"level"</s>: <s>"headway_elementary"</s>,</span>
<span class="ln" data-hl="3">    <s>"unit"</s>: <n>12</n>,</span>
<span class="ln">    <s>"current_topic"</s>: <s>"past simple"</s> },</span>
<span class="ln">  <s>"juan"</s>: { … } }</span>""") + """
  <div class="col gap">
    <div class="tree" data-b="2">books/<br>└ headway_elementary/<br>&nbsp;&nbsp;&nbsp;├ unit11_textbook.pdf<br>&nbsp;&nbsp;&nbsp;├ unit11_workbook.pdf<br>&nbsp;&nbsp;&nbsp;├ <b class="g">unit12_textbook.pdf</b><br>&nbsp;&nbsp;&nbsp;└ <b class="g">unit12_workbook.pdf</b></div>
    <div class="card" data-b="2"><code>f"books/{level}/unit{unit}_textbook.pdf"</code></div>
  </div>
</div>
<div class="callout" data-b="3">New unit = 2 PDFs + change one number. No code changes.</div>""")

# ---------------------------------------------------------------- 11 Tools
scene(
    id="s11", chapter="Chapter 6 · Tools", title="From chatbot to agent: tools",
    beats=[
        'Now, the step that turns a chatbot into an agent. A chatbot only talks. An agent can also take actions.',
        'Those actions are called tools: buttons my program offers to Claude. Mine are save progress, check progress, and set the current topic.',
        'For each tool, I give Claude a short description: its name, what it does, and an input schema: the list of information it needs, like the topic, and whether the answer was right.',
        'The key idea: Claude decides, my code does. Claude never touches my files. It only asks, and my program does the work.',
    ],
    terms=[
        term(0, "Agent", "An LLM that uses tools in a loop to reach a goal"),
        term(1, "Tool", "A function the AI can ask my code to run"),
        term(2, "input_schema", "Describes what information a tool needs"),
    ],
    html="""
<div class="row gap center" data-b="0">
  <div class="card"><b>Chatbot</b><br>💬 only talks</div>
  <div class="arr">vs</div>
  <div class="card ok"><b>Agent</b><br>💬 talks + 🛠️ does things</div>
</div>
<div class="row gap center wrap" data-b="1" style="margin:22px 0">
  <div class="chip">save_progress</div><div class="chip">get_progress</div><div class="chip">set_current_topic</div>
</div>
<div data-b="2">""" + code(
"""<span class="ln">tools = [{</span>
<span class="ln">  <s>"name"</s>: <s>"save_progress"</s>,</span>
<span class="ln">  <s>"description"</s>: <s>"Save the result of an exercise"</s>,</span>
<span class="ln">  <s>"input_schema"</s>: {<s>"type"</s>: <s>"object"</s>, <s>"properties"</s>: {</span>
<span class="ln">      <s>"topic"</s>:   {<s>"type"</s>: <s>"string"</s>},</span>
<span class="ln">      <s>"correct"</s>: {<s>"type"</s>: <s>"boolean"</s>},</span>
<span class="ln">      <s>"note"</s>:    {<s>"type"</s>: <s>"string"</s>} }}</span>
<span class="ln">}]</span>""") + """</div>
<div class="callout" data-b="3">Claude decides · my code does</div>""")

# ---------------------------------------------------------------- 12 Agent loop
scene(
    id="s12", chapter="Chapter 6 · Tools", title="The agent loop",
    beats=[
        "Here's how that works, step by step. This is the agent loop. My program sends Rosario's message, plus the list of tools.",
        'If Claude wants a tool, it stops, and its stop reason says: tool use. It also says which tool, and with what information.',
        "A function called the dispatcher looks at the tool's name, and runs the right piece of my code: for example, saving her score.",
        'The outcome goes back to Claude as a tool result, and Claude continues.',
        "When Claude doesn't need any more tools, it's done, and the answer goes to Rosario. One message can loop several times: check progress first, then save it.",
        'Those progress files are long-term memory: they last forever, while the chat history is short-term.',
    ],
    terms=[
        term(1, "stop_reason", "Why Claude stopped: \"tool_use\" or finished"),
        term(2, "Dispatcher", "run_tool: picks the right function by name"),
        term(3, "tool_result", "The tool's answer, sent back to Claude"),
        term(5, "Long-term memory", "Saved across conversations: progress/*.json"),
    ],
    html="""
<div class="loop">
  <div class="lp n1" data-b="0">📨 Send messages + tools to Claude</div>
  <div class="lp d" data-b="1"><div class="diamond sm">stop_reason<br>==<br>"tool_use"?</div></div>
  <div class="lp n2" data-b="2">🛠️ run_tool(name, input)<br><small>runs save_progress / get_progress…</small></div>
  <div class="lp n3" data-b="3">↩️ send tool_result back</div>
  <div class="lp n4" data-b="4">✅ finished → reply to Rosario</div>
  <div class="lp file" data-b="5">💾 progress/rosario.json<br><small>long-term memory</small></div>
  <svg class="loopsvg" viewBox="0 0 1300 640">
    <defs><marker id="ah" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#8fb3ff"/></marker></defs>
    <path data-b="1" d="M330 120 L520 120" class="ln-a"/>
    <path data-b="2" d="M760 120 L925 120" class="ln-a"/>
    <text data-b="2" x="815" y="100" class="lbl">yes</text>
    <path data-b="3" d="M1060 175 L1060 330" class="ln-a"/>
    <path data-b="3" d="M940 380 L330 380 L200 180" class="ln-a"/>
    <path data-b="4" d="M640 225 L640 465" class="ln-a"/>
    <text data-b="4" x="655" y="330" class="lbl">no</text>
    <path data-b="5" d="M1275 185 L1275 462" class="ln-a dash"/>
  </svg>
</div>""")

# ---------------------------------------------------------------- 13 Voice notes
scene(
    id="s13", chapter="Chapter 7 · Voice notes", title="Voice notes: a pipeline",
    beats=[
        "Claude can't hear audio. So for voice notes, I built a pipeline: a fixed chain of steps, like an assembly line.",
        'The voice note goes to ElevenLabs, a speech-to-text service, which turns it into words, and gives a language code: spa for Spanish, eng for English.',
        "If she speaks Spanish, it's a question. If she speaks English, it's speaking practice, and the tutor corrects it.",
        'Since Claude only gets the words, it can correct grammar and vocabulary, but not pronunciation. ElevenLabs needs its own secret key, stored the same way.',
    ],
    terms=[
        term(0, "Pipeline", "A fixed chain of steps"),
        term(1, "STT", "Speech-to-text: audio → words"),
        term(1, "language_code", "The detected language: spa or eng"),
    ],
    html="""
<div class="flow5">
  <div class="node" data-b="0"><div class="ico">🎤</div><b>Voice note</b><span>.m4a / .ogg</span></div>
  <div class="arr" data-b="1">→</div>
  <div class="node" data-b="1"><div class="ico">🗣️</div><b>ElevenLabs</b><span>scribe_v3 (STT)</span></div>
  <div class="arr" data-b="1">→</div>
  <div class="node" data-b="1"><div class="ico">📝</div><b>text + language</b><span>"I goed to…" · eng</span></div>
  <div class="arr" data-b="2">→</div>
  <div class="node n-claude" data-b="2"><div class="ico">✳️</div><b>Claude</b><span>spa = question<br>eng = practice → correct</span></div>
  <div class="arr" data-b="2">→</div>
  <div class="node" data-b="2"><div class="ico">💾</div><b>save_progress</b><span>tool</span></div>
</div>
<div class="row gap center" data-b="3" style="margin-top:40px">
  <div class="card ok">✓ grammar · ✓ vocabulary</div>
  <div class="card warn">✗ pronunciation (Claude never hears the sound)</div>
  <div class="card"><code>ELEVENLABS_API_KEY</code> in ~/.zshrc</div>
</div>""")

# ---------------------------------------------------------------- 14 Brain & channel
scene(
    id="s14", chapter="Chapter 8 · Brain and channel", title="Splitting the code: one brain, many channels",
    beats=[
        'Up to here, everything was one program I used in the terminal. WhatsApp works differently: one message comes in, one reply goes out.',
        'So I split the code into a brain and channels. {tutor.py|tutor dot py} is the brain: the instructions, the tools, the books, and one main function, handle message, that takes a message and returns a reply.',
        'Channels are the ways messages arrive. {chat.py|chat dot py} is for testing on my computer, and {server.py|server dot py} is for WhatsApp. Both import the brain, meaning they borrow its function, like one call center with two phone lines.',
        "And since every WhatsApp message arrives on its own, each person's conversation is saved in a file, and loaded again for the next message.",
    ],
    terms=[
        term(1, "handle_message", "One message in → one reply out"),
        term(1, "Brain", "tutor.py: all the thinking, no input or print"),
        term(2, "Channel", "How messages arrive: terminal or WhatsApp"),
        term(2, "import", "Using a function from another file"),
    ],
    html="""
<div class="bc">
  <div class="box ch" data-b="2"><div class="ico">⌨️</div><b>chat.py</b><span>terminal channel (testing)</span></div>
  <div class="arr" data-b="2">→</div>
  <div class="box brain" data-b="1"><div class="ico">🧠</div><b>tutor.py</b><code>handle_message(who, text,<br>audio_path, image_path)</code><span>prompt · tools · books</span></div>
  <div class="arr" data-b="2">←</div>
  <div class="box ch" data-b="2"><div class="ico">📱</div><b>server.py</b><span>WhatsApp channel</span></div>
</div>
<div class="row center" data-b="3" style="margin-top:36px">
  <div class="card"><b>conversations/rosario.json</b><br><small>saved after every reply · loaded for the next message</small></div>
</div>
<div class="row center" data-b="0" style="margin-top:26px"><div class="note">WhatsApp: one message in → one reply out</div></div>""")

# ---------------------------------------------------------------- 15 Webhook server
scene(
    id="s15", chapter="Chapter 9 · The webhook server", title="How WhatsApp reaches my code",
    beats=[
        'How does a WhatsApp message reach my program? Through a webhook: an address where another service delivers messages automatically, like a doorbell.',
        "My server is a program that stays on, waiting for the bell. I built it with Flask, a popular Python tool for servers. Each address on a server is called a route. Mine is {/webhook|slash webhook}, and it runs my code whenever a POST request arrives. POST means: here's some data. GET means: give me something.",
        'Every answer on the web carries a status code: {200|two hundred} means OK, {401|four oh one} means not allowed, {404|four oh four} means not found. My server answers {200|two hundred} right away, and works on the reply in a background thread, a separate worker. So WhatsApp never waits, and never sends the message twice.',
        'It also skips repeated messages, and a lock lets only one message use the brain at a time, so nothing gets mixed up. And with try and except, if something fails, Rosario gets a friendly: please send it again, instead of silence.',
    ],
    terms=[
        term(0, "Webhook", "A URL another service POSTs messages to"),
        term(1, "Server / Flask", "A program that stays on · a library to build one"),
        term(1, "Route · GET / POST", "An address like /webhook · ask vs send data"),
        term(2, "Status code", "200 OK · 401 not signed · 404 not found"),
        term(2, "Thread", "Work that runs in the background"),
    ],
    html="""
<div class="row gap center">
  <div class="box" data-b="0"><div class="ico">📨</div><b>POST /webhook</b><span>a new message (JSON)</span></div>
  <div class="arr" data-b="1">→</div>
  <div class="box brain" data-b="1"><div class="ico">🌶️</div><b>Flask route</b><code>@app.route("/webhook",<br>methods=["POST"])</code></div>
  <div class="col gap" data-b="2">
    <div class="card ok">⚡ answer <b>200 OK</b> immediately</div>
    <div class="card">🧵 background thread →</div>
  </div>
</div>
<div class="row gap center" data-b="3" style="margin-top:34px">
  <div class="chip">processed_ids<br><small>duplicate? ignore</small></div><div class="arr">→</div>
  <div class="chip">brain_lock<br><small>one at a time</small></div><div class="arr">→</div>
  <div class="chip">handle_message</div><div class="arr">→</div>
  <div class="chip">send reply</div><div class="arr">·</div>
  <div class="chip warnc">try / except<br><small>"envíalo de nuevo"</small></div>
</div>""")

# ---------------------------------------------------------------- 16 Kapso + signatures
scene(
    id="s16", chapter="Chapter 10 · Live on WhatsApp", title="Kapso, keys and signatures",
    beats=[
        "So, what is Kapso? To put a bot on WhatsApp, you normally need an approved account with Meta, the company behind WhatsApp. Meta kept locking my sign-up. Kapso is a company that's already approved: it's the bridge between WhatsApp and my server.",
        'Kapso does three jobs for me. It gave the tutor its own phone number. It forwards every message Rosario sends to my server. And it delivers my replies back to her WhatsApp, using my Kapso key.',
        "Kapso also seals every message, using a webhook secret: a random password only we both know. That seal is called an HMAC signature. My server checks it and rejects anything fake, so strangers who find the address can't talk to my tutor.",
        'One more file, {phones.json|phones dot json}, matches each phone number to a person. The profile then says what that person studies.',
    ],
    terms=[
        term(0, "Kapso", "An approved bridge between WhatsApp and my server"),
        term(2, "Webhook secret", "A shared random password used to sign messages"),
        term(2, "HMAC signature", "Proof a message really came from Kapso"),
        term(3, "phones.json", "Phone number → person (gitignored)"),
    ],
    html="""
<div class="flow5">
  <div class="node n-phone" data-b="0"><div class="ico">📱</div><b>WhatsApp</b><span>Rosario</span></div>
  <div class="arr" data-b="0">→</div>
  <div class="node" data-b="0"><div class="ico">Ⓜ️</div><b>Meta</b><span>owns WhatsApp</span></div>
  <div class="arr" data-b="0">⇄</div>
  <div class="node n-kapso" data-b="0"><div class="ico">🌉</div><b>Kapso</b><span>approved bridge</span></div>
  <div class="arr" data-b="2">⇄<small>sealed 🔏</small></div>
  <div class="node n-cloud" data-b="2"><div class="ico">🛡️</div><b>My server</b><span>checks the seal<br>✓ continue · ✗ reject</span></div>
</div>
<div class="row gap" style="margin-top:34px;align-items:stretch">
  <div class="jobs" data-b="1">
    <div class="jobs-title">What Kapso does for me</div>
    <div class="job">📞 Gives the tutor its own phone number</div>
    <div class="job">➡️ Forwards Rosario's messages to my server</div>
    <div class="job">⬅️ Delivers my replies back to her WhatsApp <small>(with my Kapso key)</small></div>
    <div class="job" data-b="2">🔏 Seals every message so fakes are rejected</div>
  </div>
  <div class="col gap" data-b="3" style="justify-content:center">
    <div class="card"><b>phones.json</b> · who is writing<br><code>"51987654321": "rosario"</code></div>
    <div class="card"><b>profiles.json</b> · what she studies<br><code>"rosario": {"unit": 12, …}</code></div>
  </div>
</div>""")

# ---------------------------------------------------------------- 17 Media
scene(
    id="s17", chapter="Chapter 11 · Photos and voice", title="Photos and voice notes on WhatsApp",
    beats=[
        'On the first real test, Rosario sent voice notes and photos of her book, but the tutor only read text. So I added media.',
        'Each file comes with a {media ID|media I D}: a label my server uses to download it from Kapso. A voice note goes to ElevenLabs to become words. A photo is converted, so Claude can see it.',
        "The chat history saves only a short note, photo sent, not the image itself. Otherwise I'd pay to send the same photo again with every message.",
        'Now the tutor recognized workbook page seventy-six, and guided her through it, step by step.',
    ],
    terms=[
        term(1, "Media ID", "Kapso's label for a file, used to download it"),
        term(1, "image_block", "A photo converted to base64 for Claude"),
    ],
    html="""
<div class="row gap center">
  <div class="box" data-b="1"><div class="ico">🆔</div><b>media id</b></div>
  <div class="arr" data-b="1">→</div>
  <div class="box" data-b="1"><div class="ico">⬇️</div><b>download_media</b><span>saves to audio/ or images/</span></div>
  <div class="col gap" data-b="1">
    <div class="card nowrap">🎤 → ElevenLabs → text</div>
    <div class="card nowrap">📷 → image_block (base64)</div>
  </div>
  <div class="arr" data-b="1">→</div>
  <div class="box brain" data-b="1"><div class="ico">🧠</div><b>handle_message</b></div>
</div>
<div class="row gap center" data-b="2" style="margin-top:36px">
  <div class="card warn">✗ history keeps the whole photo<br><small>re-sent & paid every turn</small></div>
  <div class="card ok">✓ history keeps <code>"[Foto enviada]"</code></div>
</div>
<div class="callout" data-b="3">📗 "Workbook page 76 · Verb forms" — recognized and guided ✓</div>""")

# ---------------------------------------------------------------- 18 Cloud
scene(
    id="s18", chapter="Chapter 12 · The cloud", title="From my laptop to Railway",
    beats=[
        'At first, the server ran on my laptop. A free tunnel, called cloudflared, gave it a temporary public address. But when the laptop went to sleep, the tutor went silent.',
        'So I moved it to Railway. Moving a program onto a server like that is called deploying. Railway is a hosting service: it rents me a computer in the cloud that never sleeps, for five dollars a month, plus what Claude charges.',
        'Railway does four jobs for me. It runs my server all day, at a fixed address. Every time I upload new code to GitHub, it updates automatically. It gives me a private disk, called a volume, for the books, profiles and progress. And it keeps my secret keys safe in its settings.',
        'Two small files tell Railway what to do: {requirements.txt|requirements dot text} lists the tools to install, and the Procfile says how to start the server, using gunicorn, a program that runs Python servers reliably.',
    ],
    terms=[
        term(1, "Railway / hosting", "Renting an always-on computer in the cloud"),
        term(1, "Deploy", "Moving my program onto that computer"),
        term(2, "Volume", "A private disk in the cloud: /data"),
        term(3, "Procfile · requirements.txt", "How to start the server · what to install"),
    ],
    html="""
<div class="row gap center" data-b="0">
  <div class="card warn">💻 laptop + temporary tunnel address<br><small>laptop sleeps → address dies → tutor goes silent ✗</small></div>
</div>
<div class="row gap center" style="margin-top:26px;align-items:center">
  <div class="box" data-b="2"><div class="ico">🐙</div><b>GitHub</b><span>my code</span></div>
  <div class="arr" data-b="2">push →<small>auto-update</small></div>
  <div class="jobs rail" data-b="1">
    <div class="jobs-title">🚂 Railway · a rented cloud computer that never sleeps · $5/month</div>
    <div class="jobgrid">
      <div class="job" data-b="2">🟢 Runs my server 24/7 at a fixed address</div>
      <div class="job" data-b="2">🔄 Updates itself on every GitHub push</div>
      <div class="job" data-b="2">🗄️ Private disk (volume): books, profiles, progress</div>
      <div class="job" data-b="2">🔑 Keeps my secret keys in its settings</div>
    </div>
    <div class="row gap" data-b="3">
      <div class="card"><b>requirements.txt</b> · tools to install</div>
      <div class="card"><b>Procfile</b> · how to start the server</div>
    </div>
  </div>
</div>""")

# ---------------------------------------------------------------- 19 Git & security
scene(
    id="s19", chapter="Git and security", title="Saving my work, and keeping keys safe",
    beats=[
        'Along the way, I used Git, which saves snapshots of my code, like save points in a game, and GitHub, which stores them online.',
        'After each step I did three things: add the files I changed; commit, which takes the snapshot with a note; and push, which uploads it.',
        "A file called {.gitignore|dot git ignore} is my do-not-upload list: the books, because they're copyrighted; the progress and conversations, because they're private; and anything with keys.",
        'My security rules: keys never in the code, and never in a chat. If one leaks, rotate it: create a new one, and delete the old. I learned that the hard way.',
    ],
    terms=[
        term(0, "Commit", "A saved snapshot of my code"),
        term(1, "Push", "Uploading my commits to GitHub"),
        term(2, ".gitignore", "Files git must never upload"),
        term(3, "Rotate a key", "Make a new key, delete the leaked one"),
    ],
    html="""
<div class="row gap center gitrow" data-b="1">
  <div class="box"><b>my files</b><span>tutor.py …</span></div><div class="arr">git add →</div>
  <div class="box"><b>staging</b></div><div class="arr">git commit →</div>
  <div class="box"><b>commit</b><span>92cd9b9</span></div><div class="arr">git push →</div>
  <div class="box"><div class="ico">🐙</div><b>GitHub</b></div>
</div>
<div class="row gap" style="margin-top:34px;align-items:flex-start">
  <div class="card" data-b="2"><b>.gitignore</b><br><code>books/<br>progress/<br>conversations/<br>phones.json<br>.venv/</code></div>
  <div class="card ok" data-b="3"><b>Security rules</b><br>🔑 keys in os.getenv("NAME"), never in code<br>💬 never paste keys in chats<br>♻️ leaked? rotate it</div>
</div>""")

# ---------------------------------------------------------------- 20 File map
scene(
    id="s20", chapter="The whole project", title="Every file, and why it exists",
    beats=[
        "So here's every file, and the question it answers.",
        '{tutor.py|tutor dot py} is the brain. {chat.py|chat dot py} and {server.py|server dot py} are the two ways in.',
        "{profiles.json|profiles dot json} says what each person studies. {phones.json|phones dot json} says who's writing.",
        'The books folder holds the PDFs. The progress folder is long-term memory, and the conversations folder is short-term memory.',
        'And for Railway: the requirements list, the Procfile, and the do-not-upload list. Claude only ever sees what my program chooses to send.',
    ],
    terms=[],
    html="""
<div class="filemap">
  <div class="fm" data-b="1"><code>tutor.py</code><span>the brain: prompt, tools, books, handle_message</span></div>
  <div class="fm" data-b="1"><code>chat.py</code><span>terminal channel for testing</span></div>
  <div class="fm" data-b="1"><code>server.py</code><span>WhatsApp channel: webhook, signature, media</span></div>
  <div class="fm" data-b="2"><code>profiles.json</code><span>what each person studies (level, unit, topic)</span></div>
  <div class="fm" data-b="2"><code>phones.json</code><span>who is writing (phone → name)</span></div>
  <div class="fm" data-b="3"><code>books/</code><span>unit PDFs: the grounding</span></div>
  <div class="fm" data-b="3"><code>progress/</code><span>long-term memory (tools write it)</span></div>
  <div class="fm" data-b="3"><code>conversations/</code><span>short-term memory (6 h / 40 messages)</span></div>
  <div class="fm" data-b="4"><code>requirements.txt</code><span>libraries Railway installs</span></div>
  <div class="fm" data-b="4"><code>Procfile</code><span>how Railway starts the server</span></div>
  <div class="fm" data-b="4"><code>.gitignore</code><span>what never goes to GitHub</span></div>
</div>
<div class="callout" data-b="4">Claude only sees what my code chooses to send.</div>""")

# ---------------------------------------------------------------- 21 Debugging
scene(
    id="s21", chapter="Lessons from the bugs", title="What the bugs taught me",
    beats=[
        'A few lessons from the bugs.',
        'When Python crashes, it prints an error report called a traceback. Read it from the bottom: the last line says what went wrong.',
        "Once, a hint gave away the answer. Claude followed the words of my rule, not its spirit. So I showed it a bad hint and a good hint. Each test like that is an eval: find a failure, fix it, test again. It's quality assurance for AI.",
        'And check the simple things first. A broken key turned out to be two lines accidentally glued together in a settings file.',
    ],
    terms=[
        term(1, "Traceback", "Python's error report: read it bottom-up"),
        term(2, "Eval", "A test that checks the AI answers well"),
    ],
    html="""
<div class="row gap" style="align-items:flex-start">
  <div class="card log" data-b="1"><code>Traceback (most recent call last):<br>&nbsp;&nbsp;File "server.py", line 88 …<br>&nbsp;&nbsp;File "tutor.py", line 41 …<br><b class="r">FileNotFoundError: '/datalike'</b> ⟵ read this first</code></div>
  <div class="col gap" data-b="2">
    <div class="card warn"><b>Bad hint</b><br>"She has + never + been + to Rome"</div>
    <div class="card ok"><b>Good hint</b><br>"¿Qué forma de 'be' va después de 'has'?"</div>
  </div>
</div>
<div class="card log" data-b="3" style="margin-top:28px"><code>export ELEVENLABS_API_KEY=sk_…<b class="r">export</b> KAPSO_WEBHOOK_SECRET=…</code><br><small>no final line break → the next echo &gt;&gt; glued two lines together</small></div>""")

# ---------------------------------------------------------------- 22 Recap
scene(
    id="s22", chapter="Recap", title="The four big ideas",
    beats=[
        "Let's put it all together. Four big ideas.",
        'One: the AI has no memory. The memory is my program and my files.',
        "Two: tokens are money. Send only what's needed, and reuse what repeats.",
        'Three: an agent is an AI plus tools, in a loop. The AI decides, my code does.',
        "Four: it's an assembly line, and the AI is just one station in the middle.",
        'So if someone asks how I built it, I can say: I built a program that gives Claude the right book pages, memory, and tools, and connected it to WhatsApp through Kapso, running nonstop on Railway.',
    ],
    terms=[],
    html="""
<div class="grid4">
  <div class="idea" data-b="1"><div class="num">1</div><b>No memory</b><span>memory = my program + my files</span></div>
  <div class="idea" data-b="2"><div class="num">2</div><b>Tokens are money</b><span>send only what's needed · cache</span></div>
  <div class="idea" data-b="3"><div class="num">3</div><b>LLM + tools in a loop</b><span>Claude decides, my code does</span></div>
  <div class="idea" data-b="4"><div class="num">4</div><b>An assembly line</b><span>the AI is one station in the middle</span></div>
</div>
<div class="quote" data-b="5">"I built a program that gives Claude the right book pages, memory and tools, and connected it to WhatsApp through Kapso, running nonstop on Railway."</div>""")
