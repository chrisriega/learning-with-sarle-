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
        "This is the story of how I built my first AI agent: an English tutor that lives on WhatsApp and helps my parents, Rosario and Juan, with their English course.",
        "By the end of this video, you'll know every piece, every word, and why I built it this way.",
    ],
    terms=[],
    html="""
<div class="titlecard">
  <div class="tc-left">
    <div class="kicker">Building my first AI agent</div>
    <h1 class="big">How I built an AI English tutor<br>that lives on <span class="g">WhatsApp</span></h1>
    <div class="sub" data-b="1">Every piece · every word · and why it was built this way</div>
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
        "If someone asks me how I did it, here is the short answer.",
        "Rosario sends a WhatsApp message: text, a voice note, or a photo of her book.",
        "A service called Kapso passes it to my server, which runs in the cloud on Railway.",
        "My Python code, the brain, loads her profile, her conversation, and the pages of her book, and sends it all to Claude, the AI.",
        "Claude writes an explanation in Spanish, can ask my code to save her progress, and the reply travels back to her phone.",
        "Everything else in this video is the detail behind those five steps.",
    ],
    terms=[],
    html="""
<div class="flow5">
  <div class="node n-phone" data-b="1"><div class="ico">📱</div><b>Rosario's WhatsApp</b><span>text · voice note · photo</span></div>
  <div class="arr" data-b="2">→</div>
  <div class="node n-kapso" data-b="2"><div class="ico">🔌</div><b>Kapso</b><span>the pipe to WhatsApp</span></div>
  <div class="arr" data-b="2">→</div>
  <div class="node n-cloud" data-b="2"><div class="ico">☁️</div><b>My server</b><span>server.py on Railway</span></div>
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
        "First, the basic words. Claude is an LLM, a large language model: an AI that reads text and writes text.",
        "I don't use it through the chat website. My program talks to it through the API: a way for one program to talk to another over the internet.",
        "To prove it's me, my code sends an API key, a secret password. It never goes inside the code, in a chat, or on GitHub.",
        "Claude reads and writes in tokens: small pieces of text, about three quarters of a word. I pay for every token I send, and output tokens cost five times more.",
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
        "The most important idea of all: Claude has no memory. Every API call starts from zero.",
        "So if the tutor seems to remember Rosario, that memory is my code and my files, never the model.",
        "Keep that in mind, because almost every file in this project exists to give Claude the context it can't keep by itself.",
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
        "Then I set up my computer. The terminal is a window where I type commands instead of clicking.",
        "I installed Python, the programming language, and VS Code, the editor where I write it. I typed the code myself, without AI help, to learn.",
        "I created a virtual environment: a private box of libraries just for this project. When I see {(.venv)|dot venv} in the terminal, I'm inside the box.",
        "With pip, Python's installer, I added the anthropic library, also called the SDK: code Anthropic wrote so calling Claude is easy.",
        "And I saved my key as an environment variable in a settings file called {~/.zshrc|Z S H R C}, so my code can read it without the key ever being written down.",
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
        "My first program was just a few lines.",
        "It creates a client: the object that connects to Claude.",
        "Then it sends a request: which model, the maximum length of the answer, and a list of messages. Each message has a role: user is the person, assistant is Claude.",
        "The response comes back in content blocks, plus the usage: how many tokens went in and out. My first question cost about three hundredths of a cent.",
        "I chose Claude Haiku, the cheap and fast model, because the topic isn't hard.",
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
        "With no instructions, Claude answered like a textbook: long, technical, and in English. So I added a system prompt: permanent instructions sent with every request.",
        "Mine says: explain in Spanish, give the book's answers in English, make sure they understand why, and never give the exercise answer directly.",
        "I wrote it in Spanish, which helps Claude answer in Spanish.",
        "But I learned a hard rule: prompts guide, code guarantees. Claude sometimes ignored my rules, like using double asterisks for bold, which WhatsApp shows wrong. Anything that must always happen goes in code.",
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
        "To have a real conversation, I keep a list called history, with every message so far.",
        "Each turn, I add the new question, send the whole list, and add Claude's answer to it. Claude reads everything again, and seems to remember.",
        "The catch: more turns mean more input tokens, so more cost.",
        "Later I added limits. After six hours of silence, a fresh conversation starts, and only the last forty messages are kept, so cost can't grow forever.",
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
        "Next, the books. I wanted the tutor to answer from Rosario's actual textbook, not from general knowledge. That's called grounding, and it prevents hallucinations: confident answers that are false.",
        "First I tried text extraction, with a library called pypdf. It found zero characters, because my textbook is a scan: just pictures of pages.",
        "The fix was vision. Claude can look at pages as images. I send each PDF as a document block, encoded in base64, which turns a file into text.",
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
        "But how big is a unit? Before spending money, I used count tokens, a free call that measures. One unit, textbook plus workbook, is about thirty-three thousand tokens.",
        "That fits easily, so I send the whole unit. And with prompt caching, content I resent a few minutes ago costs much less. My logs proved it: four new tokens, thirty-four thousand from the cache.",
        "Why not RAG, where you search your documents and send only the matching pieces? Because a unit is small enough to send whole. That's simpler, and more accurate. RAG makes sense when the material is too big, like many books.",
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
        "Rosario and Juan are at different levels and units, so each needs a profile. Saved data like that is called state.",
        "I store it in JSON, a simple text format for data, in a file called profiles dot json.",
        "I separated content from users. The books live in folders by level and unit. A profile just points to them, and a function builds the right file path.",
        "So when Rosario moves to unit twelve, I add two PDFs and change one number. No code changes.",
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
        "Now, the step that turns a chatbot into an agent. A chatbot only talks. An agent also does things, by using tools.",
        "A tool is a function my code runs, which Claude can ask for. Mine are save progress, get progress, and set current topic.",
        "I describe each tool to Claude with a name, a description, and an input schema: what information it needs, like the topic, whether the answer was correct, and a note.",
        "The key idea: Claude decides, my code does. Claude never touches my files. It only asks.",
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
        "Here is the agent loop. My code sends the message, and the list of tools, to Claude.",
        "If Claude needs a tool, it stops with the reason tool use, and says which tool, and with what inputs.",
        "My dispatcher, a function called run tool, looks at the name and runs the right Python function.",
        "The result goes back to Claude as a tool result, and the loop repeats.",
        "When Claude stops for any other reason, it has finished, and the text goes to Rosario. One message can go around the loop several times: for example, get progress first, then save progress.",
        "The progress files are long-term memory: they last forever, while the history lasts one conversation.",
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
        "Claude can't hear audio. So for voice notes, I built a pipeline: a fixed chain of steps.",
        "The voice note goes to ElevenLabs, a speech-to-text service, which returns the words, and the language.",
        "If she speaks Spanish, it's a question. If she speaks English, it's speaking practice, and the tutor corrects it.",
        "Because Claude only gets text, it can correct grammar and vocabulary, but not pronunciation. And that's a second API key, also kept in the {~/.zshrc|Z S H R C} file.",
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
        "Up to here, everything lived in one program that asked questions in the terminal. WhatsApp needs something different: one message in, one reply out.",
        "So I split the code. {tutor.py|tutor dot py} is the brain: the prompt, the tools, the books, and one main function, handle message, which takes who is writing, plus the text, audio, or photo, and returns a reply. It never asks or prints anything.",
        "{chat.py|chat dot py} is a thin channel, for testing in the terminal. Later, {server.py|server dot py} became a second channel, for WhatsApp. Both call the same brain.",
        "And since each WhatsApp message arrives on its own, the conversation is saved per person, in a conversations folder, and loaded again for the next message.",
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
        "How does WhatsApp reach my code? With a webhook: a web address where another service sends me messages automatically.",
        "{server.py|server dot py} is a server: a program that stays on, waiting. I built it with Flask, a Python library for servers. It has a route, slash webhook, that runs a function whenever a POST request arrives, meaning: here's some data.",
        "It answers two hundred, which means OK, right away, and handles the message in a background thread, so WhatsApp never waits or resends.",
        "It remembers message I Ds to ignore duplicates, and a lock lets only one message use the brain at a time. If something fails, try and except sends a friendly: please send it again, instead of silence.",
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
        "To connect to WhatsApp, you normally need a Meta developer account. Meta kept locking mine, so I used Kapso: a company with an approved WhatsApp setup, that acts as the pipe between WhatsApp and my server. It gave the tutor a US phone number.",
        "My code sends replies through Kapso's API, with a Kapso API key.",
        "Kapso also signs every message with a webhook secret. My server recalculates that signature, called an H MAC, and rejects anything that doesn't match, with a four oh one. So strangers who find the address can't talk to my tutor.",
        "A separate file, phones dot json, says who is writing, by phone number. profiles dot json says what that person studies.",
    ],
    terms=[
        term(0, "Kapso", "An approved pipe between WhatsApp and my server"),
        term(2, "Webhook secret", "A shared random password used to sign messages"),
        term(2, "HMAC signature", "Proof a message really came from Kapso"),
        term(3, "phones.json", "Phone number → person (gitignored)"),
    ],
    html="""
<div class="flow5">
  <div class="node n-phone" data-b="0"><div class="ico">📱</div><b>WhatsApp</b><span>Rosario</span></div>
  <div class="arr" data-b="0">→</div>
  <div class="node" data-b="0"><div class="ico">Ⓜ️</div><b>Meta</b></div>
  <div class="arr" data-b="0">→</div>
  <div class="node n-kapso" data-b="0"><div class="ico">🔌</div><b>Kapso</b><span>+1 US number</span></div>
  <div class="arr" data-b="2">→<small>signed</small></div>
  <div class="node n-cloud" data-b="2"><div class="ico">🛡️</div><b>signature_ok?</b><span>✓ continue · ✗ 401</span></div>
</div>
<div class="returnline" data-b="1">⟵ reply: requests.post(Kapso send API, header X-API-Key: KAPSO_API_KEY)</div>
<div class="row gap center" data-b="3" style="margin-top:30px">
  <div class="card"><b>phones.json</b><br><code>"51987654321": "rosario"</code><br><small>who is writing</small></div>
  <div class="arr">→</div>
  <div class="card"><b>profiles.json</b><br><code>"rosario": {"unit": 12, …}</code><br><small>what she studies</small></div>
</div>""")

# ---------------------------------------------------------------- 17 Media
scene(
    id="s17", chapter="Chapter 11 · Photos and voice", title="Photos and voice notes on WhatsApp",
    beats=[
        "On the first real test, Rosario sent voice notes and photos of her book, and the tutor could only read text. So I added media.",
        "The server asks Kapso for a download link using the media I D, and saves the file. A voice note goes through ElevenLabs. A photo is turned into base64, so Claude can see it.",
        "The history saves only a short note, photo sent, never the image itself. So it isn't re-sent, and paid for, on every turn.",
        "Now the tutor recognized workbook page seventy-six, and guided her through it, step by step.",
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
        "At first, the server ran on my laptop. A free tunnel, called cloudflared, gave it a temporary public address. But when the Mac slept, the tunnel died, the address changed, and the tutor went silent.",
        "So I deployed it, meaning I moved it to a computer in the cloud that's always on: Railway.",
        "Railway pulls my code from GitHub, and redeploys on every push. A private disk, called a volume, holds the books, profiles, progress and conversations, which never go to GitHub.",
        "My five keys live in Railway's variables. A Procfile starts the server with gunicorn, one worker and four threads, so the lock and the duplicate check still work. And {requirements.txt|requirements dot text} lists the libraries to install. It costs five dollars a month, plus the Claude API.",
    ],
    terms=[
        term(0, "Tunnel", "A temporary public URL that forwards to my laptop"),
        term(1, "Deploy", "Moving my program to an always-on cloud computer"),
        term(2, "Volume", "A private disk in the cloud: /data"),
        term(3, "Procfile / gunicorn", "How Railway starts the server"),
        term(3, "requirements.txt", "The list of libraries to install"),
    ],
    html="""
<div class="row gap center" data-b="0">
  <div class="card warn">💻 laptop server.py → 🚇 tunnel (trycloudflare.com)<br><small>Mac sleeps → tunnel dies → new URL → silence ✗</small></div>
</div>
<div class="row gap center" style="margin-top:28px">
  <div class="box" data-b="2"><div class="ico">🐙</div><b>GitHub</b><span>CARE1208/english-tutor-agent</span></div>
  <div class="arr" data-b="2">git push →</div>
  <div class="rail" data-b="1">
    <div class="rail-title">🚂 Railway · always on</div>
    <div class="row gap">
      <div class="card" data-b="2"><b>Service (code)</b><br><small>redeploys on every push</small></div>
      <div class="card" data-b="2"><b>Volume /data</b><br><small>books/ · profiles.json · phones.json<br>progress/ · conversations/</small></div>
    </div>
    <div class="row gap" data-b="3">
      <div class="card"><b>Variables</b><br><small>5 keys + DATA_DIR=/data</small></div>
      <div class="card"><b>Procfile</b><br><small>gunicorn · 1 worker · 4 threads</small></div>
      <div class="card"><b>requirements.txt</b><br><small>libraries to install</small></div>
    </div>
  </div>
</div>
<div class="note" data-b="3">english-tutor-agent-production.up.railway.app · $5/month + Claude API</div>""")

# ---------------------------------------------------------------- 19 Git & security
scene(
    id="s19", chapter="Git and security", title="Saving my work, and keeping keys safe",
    beats=[
        "All along, I used Git to save snapshots of my code, called commits, and GitHub to store them online.",
        "My routine after each stage: git add the files by name, git commit with a message, and git push to upload.",
        "A file called dot git ignore lists what must never be uploaded: the books, because they're big and copyrighted; progress and conversations, because they're personal; and the keys.",
        "My security rules: keys never in code, never in chats. If one leaks, rotate it: make a new one, and delete the old. I learned that one the hard way.",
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
        "So here is every file, and why it exists.",
        "{tutor.py|tutor dot py} is the brain. {chat.py|chat dot py} and {server.py|server dot py} are the two channels.",
        "profiles dot json says what each person studies, and phones dot json says who is writing.",
        "The books folder holds the PDFs, the progress folder is long-term memory, and the conversations folder is short-term memory.",
        "And for the cloud: {requirements.txt|requirements dot text}, the Procfile, and dot git ignore. Every file answers one question, and Claude only ever sees what my code chooses to send.",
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
        "A few lessons from the bugs.",
        "Read a traceback, Python's error report, from the bottom up: the last line says what went wrong.",
        "A hint once gave away the answer. The model followed the words of my rule, not its intent. So I showed it a bad hint, and a good hint. Every test like that is an eval: find a failure, fix it, test again.",
        "And check the simple things first. A broken key turned out to be two lines glued together in my settings file, because it had no final line break.",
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
        "Let's put it all together. The four big ideas.",
        "One: Claude has no memory. The memory is my code and my files.",
        "Two: tokens are money. Send only what's needed, and cache what repeats.",
        "Three: an agent is an LLM plus tools, in a loop. Claude decides, my code does.",
        "Four: an agent is a pipeline, and Claude is only the middle box.",
        "So next time someone asks how I built it, I can say: I built a Python brain that gives Claude the right book pages, memory, and tools, and connected it to WhatsApp through a webhook server running in the cloud.",
    ],
    terms=[],
    html="""
<div class="grid4">
  <div class="idea" data-b="1"><div class="num">1</div><b>No memory</b><span>memory = my code + my files</span></div>
  <div class="idea" data-b="2"><div class="num">2</div><b>Tokens are money</b><span>send only what's needed · cache</span></div>
  <div class="idea" data-b="3"><div class="num">3</div><b>LLM + tools in a loop</b><span>Claude decides, my code does</span></div>
  <div class="idea" data-b="4"><div class="num">4</div><b>A pipeline</b><span>Claude is the middle box</span></div>
</div>
<div class="quote" data-b="5">"I built a Python brain that gives Claude the right book pages, memory and tools, and connected it to WhatsApp through a webhook server running in the cloud."</div>""")
