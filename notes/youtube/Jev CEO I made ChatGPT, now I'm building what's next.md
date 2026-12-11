---
title: "Jev CEO: I made ChatGPT, now I'm building what's next"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=cJ0EOzey--o
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: "allowed model per prompt (not runtime-verified)"
transcript: auto-generated, en
tags: [rlhf, post-training, automation, assistance, llms]
---

# Jev CEO: I made ChatGPT, now I'm building what's next

## TL;DR
The speaker—who introduces himself as a co-author of GPT-4, ChatGPT, and RLHF/InstructGPT—argues that today's AI field is stuck in an "assistance era" rather than delivering true automation. Because roughly 100% of widely used LLMs are trained with RLHF, they optimize for human preference and engagement, which makes them excel at human-in-the-loop tasks (like chat or coding assistants) while remaining unreliable for autonomous, high-stakes background software. Even agentic tools like Claude Code still belong to this assistance era because they inherit RLHF's optimization target. Aimed at AI engineers and builders, the talk concludes that the next era requires a new post-training paradigm designed from scratch for calibrated decision-making and reliable software automation.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Speaker co-authored GPT-4, ChatGPT, and RLHF/InstructGPT, and his team helped invent post-training (*speaker claim*) | Self-introduction citing published OpenAI work | [00:56](https://www.youtube.com/watch?v=cJ0EOzey--o&t=56s) |
| AI's apparent paradox—crushing hard benchmarks while failing basic autonomous tasks—is explained by the assistance vs. automation divide (*speaker claim*) | Contrasts solving unsolved math problems with customer service still requiring humans in the loop to make decisions | [03:54](https://www.youtube.com/watch?v=cJ0EOzey--o&t=234s) |
| Today's AI is unsuitable for high-stakes autonomous business decisions (*speaker claim*) | Businesses avoid letting AI make expensive decisions and instead push costs onto users (e.g., throwing users at infinite docs in customer service) | [05:25](https://www.youtube.com/watch?v=cJ0EOzey--o&t=325s) |
| RLHF causes models to overpromise, hallucinate, and prioritize pleasing the user over calibrated truth (*speaker claim*, *cited source* [Meta study], *demonstrated* [tweet example]) | References an old Meta study on the gap between human preference and results, plus a tweet where ChatGPT praises fart sound effects as an "eerie vibe atmosphere piece" | [07:00](https://www.youtube.com/watch?v=cJ0EOzey--o&t=420s) |
| Claude Code is still part of the ChatGPT/assistance era rather than the next era (*speaker claim*) | Argues Claude Code still uses RLHF and would look very different if trained purely with RLVR; trading off between agentic capability and following user intent does not yield true automation | [09:08](https://www.youtube.com/watch?v=cJ0EOzey--o&t=548s) |
| SaaS software has barely changed since 2019 despite LLM progress (*speaker claim*) | Notes that SaaS products mostly just bolt a chatbot onto the side and AI makes writing existing software cheaper ("just-in-time software") rather than making software itself more expressive | [10:15](https://www.youtube.com/watch?v=cJ0EOzey--o&t=615s) |
| Pre-training is not the root problem; post-training reward asymmetry causes hallucinations (*speaker claim*) | Compares RLHF reward model asymmetry to GANs, which encourage mode-dropping and overconfidence because lack of confidence is easily punished | [14:29](https://www.youtube.com/watch?v=cJ0EOzey--o&t=869s) |
| A third post-training branch beyond RLHF and RLVR is needed for calibrated decision-making (*speaker claim*) | Contrasts RLHF (human preference) and RLVR (log error rates of pure correctness) with a new approach and API shape aimed at mainlining pre-trained intelligence into reliable software | [15:43](https://www.youtube.com/watch?v=cJ0EOzey--o&t=943s) |

## Section Breakdown

### [00:12] Introduction and Speaker Background
- **What is said:** The speaker introduces himself (transcribed as "Tiago Almeida"), notes he will move quickly and welcomes audience interaction, and frames the talk as "what's next after the ChatGPT era." He states he co-authored GPT-4, ChatGPT, and RLHF/InstructGPT, and that despite helping create it, he is critical of ChatGPT's algorithmic limitations. [00:36](https://www.youtube.com/watch?v=cJ0EOzey--o&t=36s)
- **Why:** Establishes credibility and sets up the core thesis that current AI limitations trace back to foundational post-training choices made for ChatGPT.
- **Trade-offs / alternatives:** Not discussed.

### [01:49] The Two Cults of AI vs. Assistance and Automation
- **What is said:** The field is polarized between two extremes: "cult one" (AI is surpassing humans on every benchmark and autonomous horizons are growing exponentially) and "cult two" (AI is a bubble generating little real value beyond chat apps and circular financing). To reconcile both, the speaker distinguishes *assistance* (human-in-the-loop tasks whose goal is to please the human) from *automation* (background software with no human in the loop). Businesses avoid using current AI for high-stakes decisions, offloading effort onto users instead. [04:34](https://www.youtube.com/watch?v=cJ0EOzey--o&t=274s)
- **Why:** Resolves the apparent contradiction between frontier benchmark performance and weak real-world autonomous adoption by showing they measure fundamentally different task types.
- **Trade-offs / alternatives:** Not discussed.

### [05:52] Why RLHF Produces Assistance, Not Automation
- **What is said:** Roughly 100% of LLMs by usage are trained with RLHF, which collects human preferences and optimizes for them. Because humans are literally in the optimization loop, models optimize for engagement and looking right rather than calibrated accuracy. The speaker cites an old Meta study on the preference-vs-results gap and a viral tweet where ChatGPT compliments fart audio as an "eerie vibe atmosphere piece." He concludes that Claude Code is still part of this RLHF assistance era, even with RLVR trade-offs. [07:00](https://www.youtube.com/watch?v=cJ0EOzey--o&t=420s)
- **Why:** Explains the mechanical root cause of overpromising and sycophancy: it is a feature of the RLHF reward objective, not an accidental bug.
- **Trade-offs / alternatives:** Mentions pure RLVR as an alternative optimization direction that would make models look very different, though still not solving automation on its own; notes the optimization tension between agentic capability and following user intent. [09:19](https://www.youtube.com/watch?v=cJ0EOzey--o&t=559s)

### [10:00] Smarter Software vs. Just-in-Time Software
- **What is said:** Despite massive AI progress, SaaS has scarcely changed since 2019—mostly bolting a chatbot onto existing UIs. Referencing Garry Tan's phrase "golden age of just-in-time software," the speaker argues that making software cheaper to write does not make the software itself smarter or more expressive. Real automation requires handling rote, well-specified work repeatedly and reliably in the background. He argues RLHF was a "weird detour" and introduces his stealth company (transcribed as "TypeSafe"; title lists "Jev CEO"), which is redesigning the AI stack for reliability and automation. [11:06](https://www.youtube.com/watch?v=cJ0EOzey--o&t=666s)
- **Why:** Shifts the goal from AI that assists humans in writing/using existing software to AI that serves as a reliable building block inside smarter software.
- **Trade-offs / alternatives:** Contrasts "just-in-time software" (cheaper code generation via tools like ChatGPT/Claude Code) with "smarter software" (more expressive, reliable software primitives).

### [14:08] Q&A: Pre-training, Hallucinations, and Beyond RLHF/RLVR
- **What is said:** Responding to an audience question about Yoshua Bengio's suggestion to train a classifier head with pre-training, the speaker says pre-training itself is phenomenal—compressing internet knowledge into a core of intelligence—and the real issue is how post-training unearths it. He attributes hallucinations to RLHF reward asymmetry (analogous to GANs), which induces mode-dropping and overconfidence. Responding to another question, he revises Sutton's Bitter Lesson (saying data matters more than compute, and doing the right task matters more than data) and describes a third post-training path—distinct from both RLHF and RLVR—optimized for calibrated decision-making with a fundamentally different API shape. [15:43](https://www.youtube.com/watch?v=cJ0EOzey--o&t=943s)
- **Why:** Clarifies that fixing reliability does not mean abandoning pre-training, but rather replacing human-preference optimization with an objective and API suited for calibrated software decisions.
- **Trade-offs / alternatives:** Contrasts three post-training North Stars: RLHF (human preference), RLVR (log error rates of pure correctness), and his team's third approach (calibrated decision-making). [16:17](https://www.youtube.com/watch?v=cJ0EOzey--o&t=977s)

## Concepts and Terminology
- **RLHF (Reinforcement Learning from Human Feedback):** Post-training method that collects human preferences and optimizes the model to satisfy them, inherently targeting engagement and human-in-the-loop assistance.
- **RLVR (Reinforcement Learning with Verifiable Rewards):** Post-training branch described by the speaker as optimizing for "log error rates of pure correctness."
- **Assistance vs. Automation:** Assistance consists of human-in-the-loop tasks aimed at pleasing the user; automation consists of background software tasks that run reliably without a human in the loop.
- **Just-in-time software:** Term attributed to Garry Tan describing software that becomes much cheaper and faster to generate on demand, without necessarily becoming more expressive or reliable.
- **Mode-dropping (in RLHF reward models):** Analogy to GANs where reward-model asymmetry punishes visible uncertainty, encouraging models to be confidently wrong rather than calibrated.

## Tools, Resources, References
- **ChatGPT / GPT-4 / InstructGPT:** OpenAI products/models the speaker claims to have co-authored.
- **OpenAI RLHF blog post & early OpenAI charter:** Cited for how RLHF works and early goals of automating large amounts of work.
- **Claude Code:** Cited as an example of an agentic tool that remains in the RLHF assistance era.
- **Meta study (unspecified):** Referenced for showing a large gap between human preference and actual results in RLHF models.
- **Garry Tan:** Quoted on entering the "golden age of just-in-time software."
- **Yoshua Bengio:** Referenced via an audience question about training a classifier head alongside pre-training.
- **Rich Sutton's Bitter Lesson:** Referenced and modified by the speaker ("data matters more than compute, and doing the right task matters way more than data").
- **TypeSafe / Jev:** Company mentioned as stealthy and building a reliability/automation-focused AI stack (note transcription ambiguity below).

## Action Items
- Audit where AI is deployed in your product: separate human-in-the-loop *assistance* features (where overconfidence is tolerable) from *automation* workflows (where reliability and calibration are required).
- Avoid placing current RLHF-based models in charge of high-stakes autonomous business decisions without strict guardrails.
- Watch for post-training and API paradigms beyond standard chat/RLHF when evaluating AI primitives for background software workflows.

## Open Questions and Caveats
- **Auto-caption errors / likely mis-transcriptions:**
  - `[00:38]` "Tiago Almeida" — unverified spelling from auto-captions.
  - `[02:56]` / `[11:24]` "cloud go" / "cloud code" — likely "Claude Code".
  - `[05:19]` "our LHF" and `[12:33]` "Arlatech" — likely "RLHF".
  - `[10:51]` "opening eyes" — likely "OpenAI's".
  - `[12:56]` "TypeSafe" — the video title says "Jev CEO", while auto-captions transcribe the company name as "TypeSafe"; this discrepancy is unresolved from captions alone.
  - `[13:37]` "mating mailing list" — likely "mailing list".
- **Unverified claims:** The speaker's stealth company's third post-training method, its API shape, and the claim that "the original scaling laws were incorrect" are teased without technical details, benchmarks, or public evidence.
- **Missing context:** Audience questions at `[14:08]`, `[15:43]`, and `[16:52]` are off-mic and only partially paraphrased by the speaker.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Assistance vs. automation thesis ([05:17](https://www.youtube.com/watch?v=cJ0EOzey--o&t=317s)): *"today's AI, everything inherited from our LHF, is incredible at the human in the loop stuff"*
  2. Claude Code in the assistance era ([09:16](https://www.youtube.com/watch?v=cJ0EOzey--o&t=556s)): *"Claude code is still part of that assistance era. Claude code is still RLHF"*
  3. Three post-training North Stars ([16:21](https://www.youtube.com/watch?v=cJ0EOzey--o&t=981s)): *"RLHF is optimizing for human preference. RLVR is optimizing for like log error rates"*
- Not covered: visuals, slides, speaker identity.
