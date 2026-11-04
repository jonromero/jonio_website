Title: Qwen, Claude and Mac Mini: A love (code?) story
Category: projects
Date: 2026-10-21 11:30
Slug: qwen-claude-and-mac-mini
Image: localorca-build.gif
Tags: projects, ai, local-llm

If you have a MacMini, a $20 Claude subscription and you want to build insanely complex apps without spending MILLIONS of tokens AND also you like small animated orcas AND sometimes you **LOVE EDITING FILES NEXT TO THE A.I**, 

then you are going to love this.

As everyone, I got a Mac Mini hoping that I could run a Local Claude and do WHATEVER I WANT.

But, as everyone else, all I got was hallucinations (I mean, I was hallucinating thinking that this will work but I 
am referring to the Local LLM I was using).

So, I did what I know what to do best: 

> Build something


## Why do I need a Local LLM?

**Reason number one**: You are a geek and you like technology. 

**Reason number two**: You love privacy and you don't want to send data to another company

**Reason number three**: You want to try an LLM that does things that Claude cannot do, [like this](https://huggingface.co/LastMachine/Qwen3-8B-ZeroZero-Heretic).

Now that we got this out of our system.

## The setup

In case you are new to this and you have a Mac Mini, this is the setup you should be using. Try this and stop asking.

One Mac mini (32GB). Qwen 3.6 35B-A3B running in LM Studio. A Python script I call [LocalOrca](https://lastmachine.com/localorca/) that runs all night. The code is on [GitHub](https://github.com/jonromero/localorca).

![The LocalOrca dashboard while Qwen builds](/images/localorca-build.gif)

If something dooesn't make sense, ask Claude.

## What is LocalOrca and how does it work

You have an idea (slow clap) - let's say a budgeting app (slow clap x2).

You go:

> python orca.py new BudgetApp

and then LocalOrca asks you to describe what you want. 

You type and type and type and then CLAUDE does a small interview to make sure you know what you are building (you don't).

Then, an EPIC UI starts and you can see Claude doing the first design. You can press (P) to do a live preview as it is getting build.

You can leave comments (I don't like this flow, I don't like this button) and after Claude is done and you say I love it, you do a hand-off to your LocalLLM.

The LocalLLM has a huge list of tasks from Claude (you can also add more tasks at any time). And you can live edit any file while your LocalLLM is building.

![The dashboard: your files, the file Qwen is reading right now, its steps, the messages and the task list](/images/localorca-dashboard.png)

And that's it (actually it is a little bit more complicated to read the full technical article at the LastMachine).

Oh, and remember the MILLIONS of tokens? Press (t) and you see exactly who burned what. Qwen did 81% of the tokens. Claude did the thinking.

![Statistics for the whole project: time, tokens of every AI, one row per task](/images/localorca-stats.png)

Grab it: [github.com/jonromero/localorca](https://github.com/jonromero/localorca). Clone it, run `python3 orca.py new ~/proj/myapp "your idea"`, and watch (and have fun!).
