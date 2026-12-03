# Personal-Context-Harness

A portable personal memory for AI assistants that connects your notes, files, and conversations across models to surface forgotten ideas, ask better questions, and guide new research.

Imagine opening a notebook you kept fifteen years ago and finding a question you finally know how to answer. What would have reminded you to look? Personal Context Harness starts with that problem. Its aim is to give an AI you choose enough of your history to recognize when something from your past belongs in a conversation today.

**Project status:** Early prototype. The starter code works with a folder of Markdown or plain-text notes, including an Obsidian vault or notes exported to those formats. It finds passages by keyword, shows the question, filenames, and excerpts it selected, and lets you decide whether to send them to a supported model using your API key. The broader uses described below are the design vision. Direct Apple Notes, photo, email, and calendar connections, ongoing interviews, and background research are planned capabilities.

## Run the desktop prototype

Download the repository with **Code → Download ZIP** and extract it, or clone it with Git. In a terminal inside the extracted folder, run the following with Python 3.10 or newer and Tkinter installed (on Windows, `py` may be your Python launcher).

```sh
python desktop.py
```

Click **Preview passages locally** to try the fictional sample without an API key. Then choose a folder of Markdown or UTF-8 text notes outside the repository. Search uses keyword overlap and displays up to five passages with their filenames.

For a generated reply, install the optional client with `python -m pip install -r requirements.txt` in a virtual environment. Set the appropriate provider key in the environment that launches the app (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or `GEMINI_API_KEY`). Enter a provider-prefixed model ID available to your account, such as `anthropic/<model-id>`. Review the passages and confirm the send. The selected provider receives the question, relative filenames, and excerpts and may bill your API account. Keep private notes and keys outside the repository.

For terminal-only use, try `python app.py examples "What experiment about interruption could I run?"`.

## What a harness does

The harness is the software between your personal archive and the language model. You bring the material you want it to know. The harness selects the parts that bear on the conversation. The model uses those passages to answer, explain, ask, or suggest. Keeping the archive separate means that switching from a model by OpenAI to one by Anthropic or Google needn't mean introducing yourself all over again.

Consider a question you might actually ask: *“I'm meeting my collaborator tonight. Where did we leave off?”* A calendar entry could supply the time. Your meeting notes could supply the decision. A voice memo recorded on the walk home might contain the most important part: the reason you doubted that decision. A helpful answer would recover the disagreement and offer a starting point: *“You agreed on the experiment. On the way home you realized both theories predict the same result. Is finding a condition where they disagree what you want to do tonight?”*

## A conversation can add something lasting

In his 2023 essay, Jared Reser asked why someone would spend a few minutes each day talking to a chatbot. His answer was that the time could build something the person gets to keep. A passing observation, a correction, or an explanation given to one generation of AI could help a future system understand what the person already knows, how their views changed, and which questions still matter to them. [Read the original essay on Observed Impulse](https://www.observedimpulse.com/2023/08/a-lifetime-chat-history-with-chatbots.html).

One way to build that record is for the assistant to become a good interviewer. A photo might tell it when you visited a place. Only you can tell it that this was the afternoon your father explained why he chose his profession. A well-timed question can preserve something no camera captured. Years later, you might ask for that story while writing a family history, or simply because you would enjoy remembering the afternoon.

The same principle applies to intellectual work. With your permission, a background agent could revisit unfinished questions, look for outside evidence, and bring back a finding that changes the discussion. If it finds a paper related to an old hypothesis, it should explain which prediction the paper tests, show the note that prompted the search, and ask whether the question is still open for you.

## The roles you might choose

| Role | What a shared history makes possible |
| --- | --- |
| Companion, confidant, or humorist | Recall the story behind an inside joke, ask how a meaningful occasion turned out, or bring back a moment you once said you hoped to remember. |
| Secretary, planner, or record keeper | Reconstruct what you promised, when you changed the plan, and why. Turn a dictated thought into a journal entry you can find again. |
| Autobiographer or family historian | Build a chronology from letters, photographs, and recollections. Flag the two conflicting dates and ask who might remember which is right. |
| Muse, coauthor, or co-investigator | Connect an abandoned sketch with a recent draft. Recover your strongest objection to a hypothesis and suggest an experiment that could settle it. |
| Teacher, tutor, or mentor | Begin with an analogy you already understand. Revisit the exact step that confused you last time and see whether a different explanation helps. |
| Coach or reflective sounding board | Bring back the reasons behind a difficult choice, help you articulate what has changed, or organize observations and questions for a therapist or physician. Clinical decisions belong with qualified professionals. |
| Advisor, mediator, or review panel | Rehearse a decision from several perspectives, reconstruct each party’s stated concerns, or assemble a dated record to discuss with legal counsel. Label simulated viewpoints so you can distinguish them from what anyone actually said. |
| Creative persona or memorial avatar | Explore a historical figure through their writings, or revisit a loved one’s stories through materials shared for that purpose. Keep original words visibly distinct from generated dialogue. |

## What you should be able to control

A research collaborator, a diary, and a family historian each need a different view of the same life. The design calls for choosing which sources each role can use, inspecting the evidence behind an observation, correcting a mistaken inference, exporting a usable copy, and removing material along with conclusions derived from it. A conversation involving another person also carries that person's privacy interests. An invitation to remember your life should leave you in charge of what travels with you.

A question worth trying with the notes you already have:

> What was I trying to figure out when I wrote these notes? Show me where my thinking changed, which question I left open, and the passages that led you to that interpretation.
