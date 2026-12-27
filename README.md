<a href="https://vinimabreu.dev"><img src="assets/hero.svg" width="100%" alt="Vinicius Pereira, AI engineer and security researcher: AI systems that are grounded, tested, and honest. The model proposes, the code disposes. The model holds the conversation. Tested code makes every decision that matters. I build retrieval, agents, MCP servers, voice, automation and data pipelines with that one rule at the center. The flagships ship deterministic test suites that need no API key and show captured output from real runs, and every README is honest about the trade-offs. My client work is under NDA and stays private; these public projects are built to the same standard. I also do security research: paid bounties from Anthropic and MongoDB, and a published Canonical security advisory (Multipass, CVE-2026-139952) that credits me as reporter. Open to freelance and contract work: vinimabreu.dev. Live status: 52 public repos on a radar by launch date, the six flagships with their tests and CI state, last launch quote-gate"></a>

<p align="center">
  <a href="#proof"><img src="assets/nav-proof.svg" alt="Proof" height="30"></a>
  <a href="#flagships"><img src="assets/nav-flagships.svg" alt="Flagships" height="30"></a>
  <a href="#projects"><img src="assets/nav-projects.svg" alt="Projects" height="30"></a>
  <a href="#stack"><img src="assets/nav-stack.svg" alt="Stack" height="30"></a>
  <a href="#contact"><img src="assets/nav-contact.svg" alt="Contact" height="30"></a>
</p>

<img src="assets/divider.svg" width="100%" alt="" />

## Proof

<p align="center">
  <a href="https://vinimabreu.dev/proof"><img src="assets/proof-anthropic.svg" alt="Paid bounty: Anthropic, security report, paid. Receipt on vinimabreu.dev/proof" width="49%"></a>
  <a href="https://vinimabreu.dev/proof"><img src="assets/proof-mongodb.svg" alt="Paid bounty: MongoDB, security report, resolved and paid. Receipt on vinimabreu.dev/proof" width="49%"></a>
  <a href="https://github.com/canonical/multipass/security/advisories/GHSA-pp54-9c8c-vp5g"><img src="assets/proof-multipass.svg" alt="Published advisory: Canonical Multipass, GHSA-pp54-9c8c-vp5g, CVE-2026-139952, path traversal, credited reporter" width="49%"></a>
  <a href="https://github.com/containers/crun/pull/2166"><img src="assets/proof-crun.svg" alt="Merged upstream: containers/crun pull request 2166, reviewed and merged by the project maintainer" width="49%"></a>
  <a href="https://arxiv.org/abs/2607.18347"><img src="assets/proof-arxiv.svg" alt="Credited reviewer: arXiv 2607.18347, a reference architecture for trustworthy agentic commerce" width="49%"></a>
  <a href="https://www.verba.ing/2026/10/13/when-ai-acts-for-the-company"><img src="assets/proof-verba.svg" alt="Co-author: When AI Acts for the Company, an essay with Dimitrios S. Sfyris on Verba, October 2026, on AI systems that act on a company's behalf" width="49%"></a>
</p>

<details>
<summary><b>The crun fix in full</b></summary>

crun is the OCI runtime that Podman and CRI-O run containers with. Its passwd parser tested for a digit with `**s - '0' < 10`, a signed comparison with no lower bound: `**s` promotes to `int`, so every byte below `'0'` yields a negative value that is also below 10. Out of the 256 possible byte values, 186 kept the loop running and `'\0'` was one of them, so a passwd line whose uid field is empty walks the parser past the end of the buffer. The correct form was imported from musl in June 2020 and lost its `U` suffix 43 minutes later, in a commit that dropped it to silence `-Werror=sign-compare` on the Alpine build, which is where the affected path compiles. Traced back to that commit and fixed with an explicit range test that stays warning free without a cast. Reviewed and merged by the project maintainer.

</details>

<details>
<summary><b>The arXiv review in full</b></summary>

Invited technical reviewer on [A Decision-Centered Reference Architecture for Trustworthy Agentic Commerce](https://arxiv.org/abs/2607.18347), by Dimitrios S. Sfyris, founder of AspectSoft, published on arXiv. Credited by name for refining the separation between commercial eligibility and actor authority, payment artifacts treated as evidence rather than automatic permission, and the controls that keep AI-generated claims grounded, scoped, and verifiable.

</details>

<a href="https://github.com/vinimabreu/ai-in-practice"><img src="assets/handbook.svg" width="100%" alt="Artificial Intelligence in Practice: a free 84-page handbook that walks from what is a token to working agents with tools. Local models, RAG, agents, MCP, fine-tuning, real API costs, security, prompting as a method, and how to test AI systems so they do not embarrass you in front of a customer. Written for people starting out in AI, with every example tested by hand. CC BY-NC-SA: share it, translate it, teach with it."></a>

<p align="center"><a href="https://github.com/vinimabreu/ai-in-practice/blob/main/Artificial_Intelligence_in_Practice.pdf">Read the PDF</a> · <a href="https://github.com/vinimabreu/ai-in-practice">Star the repo</a> · <a href="https://dev.to/vinimabreu">Chapters on dev.to</a></p>

<img src="assets/divider.svg" width="100%" alt="" />

## Flagships

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/vinimabreu/revenue-loop"><img src="assets/payload-revenue-loop.svg" alt="revenue-loop: live CI state, test count and last push" width="100%"></a><br>A won CRM deal reaches Google and Meta exactly once, or waits in quarantine.</td>
<td width="50%" valign="top"><a href="https://github.com/vinimabreu/sequence-gate"><img src="assets/payload-sequence-gate.svg" alt="sequence-gate: live CI state, test count and last push" width="100%"></a><br>Decides whether the next follow-up may fire, stopping before the send and never sending twice.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/vinimabreu/tenant-fence"><img src="assets/payload-tenant-fence.svg" alt="tenant-fence: live CI state, test count and last push" width="100%"></a><br>Multi-tenant RAG where entitlements filter before top-k, so no ranking can leak across customers.</td>
<td width="50%" valign="top"><a href="https://github.com/vinimabreu/langgraph-production"><img src="assets/payload-langgraph-production.svg" alt="langgraph-production: live CI state, test count and last push" width="100%"></a><br>A LangGraph support agent with a human gate and a resume that runs exactly once.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/vinimabreu/taint-trail"><img src="assets/payload-taint-trail.svg" alt="taint-trail: live CI state, test count and last push" width="100%"></a><br>Follows an untrusted GitHub Actions value after it moves, until it dies or reaches a shell.</td>
<td width="50%" valign="top"><a href="https://github.com/vinimabreu/gifthorse"><img src="assets/payload-gifthorse.svg" alt="gifthorse: live CI state, test count and last push" width="100%"></a><br>Reads what a stranger sends without running any of it and answers BLOCK, REVIEW or NO FINDINGS, with the file and the line.</td>
</tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/safety-demo-dark.svg">
  <img src="assets/safety-demo-light.svg" alt="Three captured scenes on rotation: betorskip refuses a $84.00 return that Gemma worked out on its own, sequence-gate stops a send after the invoice is paid, refuses a replay and holds a message at 00:12 local time, and web-pilot's guardrails block a password field and an off-site jump." width="100%">
</picture>

<sub>Captured runs on rotation, each reproducible from its repo: <a href="https://github.com/vinimabreu/betorskip">betorskip</a> refusing a $84.00 return that Gemma worked out on its own, because the slip only prints To Win $64.00; <a href="https://github.com/vinimabreu/sequence-gate">sequence-gate</a> stopping a send after the invoice was paid, refusing a replay and holding a message at 00:12 in the contact's time zone; <a href="https://github.com/vinimabreu/web-pilot">web-pilot</a>'s guardrails blocking a credential field and an off-site jump.</sub>

https://github.com/user-attachments/assets/9c36119b-a972-40bf-8418-8c00f87f98ab

<p align="center"><em>▶ 60-second profile reel</em></p>

<details>
<summary><b>Notes on the six flagships</b></summary>

**[revenue-loop](https://github.com/vinimabreu/revenue-loop)**<br>
The loop most advertising stacks leave open. A CRM knows which deals closed and for how much, the ad platforms know which clicks they served, and almost nobody owns the piece in between. A won deal reaches Google's Data Manager API and the Meta Conversions API exactly once, attributed to the click that earned it, or it is quarantined with the reason named. The same customer is hashed twice, because the two vendors normalise the same email differently, and one shared normaliser is silently wrong for every gmail address in the account: the upload succeeds, the match never happens, and the campaign just looks worse than it is. Six of Meta's own published vectors are reproduced in the suite, input and expected digest both. The deterministic key holds in two places, the store and the batch, so a CRM that fires its webhook twice in one run cannot double-count a deal and turn the next upsell into a refund that never happened. No attribution identifier is ever invented, and a template that never rendered is refused rather than uploaded. 734 tests, one runtime dependency, no network, no key, no account.

**[sequence-gate](https://github.com/vinimabreu/sequence-gate)**<br>
The service a follow-up sequence asks before every send. It answers whether the next step may fire, and the order of the checks is the design: stopping signals are read before anything else, so a contact who replied on Tuesday is not chased on Wednesday, and a store that cannot answer holds rather than sends. The duplicate-send key is the case and the step rather than the provider's message id, so a replayed workflow cannot double-send; quiet hours are read on the contact's clock, including the two days a year that clock lies; frequency caps count across every sequence the contact is in; and an escalation ladder whose last rung is not a person is refused when the config loads. The three wrong implementations ship alongside and are run by the suite. 138 tests, importable n8n workflow and Make blueprint.

**[tenant-fence](https://github.com/vinimabreu/tenant-fence)**<br>
One knowledge base, many customers, and an entitlement filter that runs before the candidate set is scored instead of after it. The wrong version ships beside the right one so the suite can demonstrate the leak rather than describe it: same corpus, same question, same account, three sections returned one way and none at all the other. 369 tests, 141 of them adversarial, and every number in the README read off the offline demo.

**[langgraph-production](https://github.com/vinimabreu/langgraph-production)**<br>
A LangGraph support agent with the reliability layer that decides whether it can ship. Routing is measured against labelled fixtures with a confusion matrix, and scored on the arguments rather than just the tool name, because choosing "issue refund" correctly means nothing if the amount is wrong. Irreversible tools stop for a human, approvals are single use, and the interrupt is measured in both directions, since stopping for nothing is how a gate stops meaning anything. The process can be killed at any of 208 points in a run and resumed from disk with the effect count unchanged, and where a window genuinely cannot be closed it holds the ticket for a human instead of guessing. A CI gate fails the build when any of those numbers moves. 373 tests, no network, no API key.

**[taint-trail](https://github.com/vinimabreu/taint-trail)**<br>
The usual fix for `${{ github.event.comment.body }}` inside a `run:` block is to move the value into `env:`, which removes the finding from every scanner that looks for templates in scripts and removes nothing from the job. This follows the value after the move: through `env:`, `with:`, step outputs and into the called action, recursively, until it dies as a discrete argument with no shell in between, reaches a shell, can spoof `$GITHUB_OUTPUT` through a static heredoc delimiter, or becomes opaque, in which case it says exactly where it stopped and why instead of guessing. Every verdict is a chain with a file and line at each hop, because that is what convinces a maintainer. Modelled on a real finding in coordinated disclosure. 707 tests, one dependency, no network, no key.

**[gifthorse](https://github.com/vinimabreu/gifthorse)**<br>
Static triage for what a stranger sends: a zip of "requirements", a repository for a "coding assignment", a folder to "just review". It reads zip, tar and their compressed forms in memory and never executes, imports, extracts or follows anything, then answers BLOCK, REVIEW or NO FINDINGS with the file, the line, what would set it off and the hosts it would have contacted, defanged for a report. 24 rules look at the places a package can run without being opened as a program: a script named like a document, an active git hook, a build config that runs on load, an editor task on folder open, a download piped into a shell. A link is never followed and a file it could not read is at least REVIEW, so NO FINDINGS means nothing found, never safe. On 218 popular npm and PyPI packages it gave 169 NO FINDINGS, 49 REVIEW and 0 BLOCK. 376 tests, zero runtime dependencies, MIT.

</details>

<img src="assets/divider.svg" width="100%" alt="" />

## Projects

<details>
<summary><b>45 more public projects</b>, by area: retrieval, agents, automation, evaluation and data</summary>

**Retrieval and RAG** · *Citations you can click, an honest "I don't know", retrieval quality that is measured rather than assumed, and a fence between customers that a ranking cannot climb over.*

<a href="https://github.com/vinimabreu/on-behalf"><img src="assets/row-on-behalf.svg" width="100%" alt="on-behalf: Permission-aware RAG that asks the source, as the user, at query time"></a>
<a href="https://github.com/vinimabreu/source-of-truth"><img src="assets/row-source-of-truth.svg" width="100%" alt="source-of-truth: One queryable base from scattered sources that flags conflicts, marks stale ones and abstains honestly"></a>
<a href="https://github.com/vinimabreu/rag-chat"><img src="assets/row-rag-chat.svg" width="100%" alt="rag-chat: Chat with your docs: grounded answers with clickable citations and an honest &quot;I don't know&quot;"></a>
<a href="https://github.com/vinimabreu/rag-quality"><img src="assets/row-rag-quality.svg" width="100%" alt="rag-quality: A RAG pipeline that measures retrieval quality instead of assuming it"></a>
<a href="https://github.com/vinimabreu/mini-rag"><img src="assets/row-mini-rag.svg" width="100%" alt="mini-rag: A small, working Retrieval-Augmented Generation API (FastAPI + Chroma + Claude)"></a>

<details>
<summary>Notes on these 5</summary>

**[on-behalf](https://github.com/vinimabreu/on-behalf)**<br>
The other half of the fence: people inside the same organization, where the authority over who opens a document is Microsoft Graph or Google Drive, not the index. Every candidate is checked against the source at query time, as the signed-in user, through a modeled on-behalf-of token exchange, and enters the answer with its right named: a direct grant, a nested group, a sharing link, a site role. The index that copies ACLs at ingestion ships beside it, wrong by design, so the suite can demonstrate the leaks that a revoked grant, a group removal, and an expired sharing link each open. Fails closed, raises instead of silently filtering, 353 tests, no network, no key.

**[source-of-truth](https://github.com/vinimabreu/source-of-truth)**<br>
Centralizes scattered sources (markdown, FAQ, HTML, plaintext) into one queryable base that flags where two sources disagree, marks stale sources, and abstains honestly. Deterministic, no API key.

**[rag-chat](https://github.com/vinimabreu/rag-chat)**<br>
Chat-with-your-docs widget: grounded answers with clickable citations and a working chat UI. Key-free demo mode.

**[rag-quality](https://github.com/vinimabreu/rag-quality)**<br>
A RAG pipeline with its own eval harness (hit@k, MRR, recall@k): BM25, dense, and RRF hybrid retrieval, scored against a labeled corpus.

**[mini-rag](https://github.com/vinimabreu/mini-rag)**<br>
A small, working RAG API on FastAPI, Chroma, and Claude. The clean baseline.

</details>

**Agents and tools** · *Agents that can only do what their tool layer allows.*

<a href="https://github.com/vinimabreu/counter-clerk"><img src="assets/row-counter-clerk.svg" width="100%" alt="counter-clerk: An AI agent that works a shop&#39;s counter by chat, email and web form, and can ask for a refund that only a person can approve"></a>
<a href="https://github.com/vinimabreu/quote-gate"><img src="assets/row-quote-gate.svg" width="100%" alt="quote-gate: An OpenClaw skill that routes help desk tickets, and a code gate that accepts a route only when its quote is really in the ticket"></a>
<a href="https://github.com/vinimabreu/rosterline"><img src="assets/row-rosterline.svg" width="100%" alt="rosterline: Shift scheduling in TypeScript: Postgres row-level security, Stripe test-mode billing, and an assistant whose answers are checked against the schedule"></a>
<a href="https://github.com/vinimabreu/argv-gate"><img src="assets/row-argv-gate.svg" width="100%" alt="argv-gate: A deny-by-default PreToolUse gate for Claude Code in one std-only binary, a drop-in for switchboard&#39;s Python gate."></a>
<a href="https://github.com/vinimabreu/switchboard"><img src="assets/row-switchboard.svg" width="100%" alt="switchboard: A Claude Code back office: three markdown specialists, handoffs on disk, and a gate on every tool call"></a>
<a href="https://github.com/vinimabreu/ofrenda"><img src="assets/row-ofrenda.svg" width="100%" alt="ofrenda: An ofrenda for the people whose code still runs: one card per person, the words by a local Gemma, every quote checked against git"></a>
<a href="https://github.com/vinimabreu/ghostsubs"><img src="assets/row-ghostsubs.svg" width="100%" alt="ghostsubs: Finds recurring charges in bank and card CSV exports: each descriptor named by a local Gemma, every name checked by code"></a>
<a href="https://github.com/vinimabreu/whatran"><img src="assets/row-whatran.svg" width="100%" alt="whatran: What your coding agents ran in your terminal today, flagged by fixed rules and explained by a local Gemma"></a>
<a href="https://github.com/vinimabreu/dapraia"><img src="assets/row-dapraia.svg" width="100%" alt="dapraia: The hour to go outside tomorrow, in one line: your own words read by a local Gemma, the window picked by code"></a>
<a href="https://github.com/vinimabreu/betorskip"><img src="assets/row-betorskip.svg" width="100%" alt="betorskip: A local Gemma reads the bet slip; code checks every number and the slip&#39;s own arithmetic"></a>
<a href="https://github.com/vinimabreu/web-pilot"><img src="assets/row-web-pilot.svg" width="100%" alt="web-pilot: A browser-use agent where the model proposes one action and code disposes"></a>
<a href="https://github.com/vinimabreu/lead-quorum"><img src="assets/row-lead-quorum.svg" width="100%" alt="lead-quorum: Multi-agent lead qualifier on Google ADK + A2A that abstains instead of guessing"></a>
<a href="https://github.com/vinimabreu/multi-agent-analyst"><img src="assets/row-multi-agent-analyst.svg" width="100%" alt="multi-agent-analyst: A multi-agent crew that answers business questions no single source can"></a>
<a href="https://github.com/vinimabreu/sql-agent"><img src="assets/row-sql-agent.svg" width="100%" alt="sql-agent: Ask a database questions in plain English"></a>
<a href="https://github.com/vinimabreu/mcp-listings"><img src="assets/row-mcp-listings.svg" width="100%" alt="mcp-listings: An MCP (Model Context Protocol) server exposing a property-listings dataset to Claude as typed tools"></a>

<details>
<summary>Notes on these 15</summary>

**[counter-clerk](https://github.com/vinimabreu/counter-clerk)**<br>
An AI agent for the counter of a fictional sewing shop. It answers by chat, email and web form, looks up orders, explains machines from their manuals with the page cited, and books repairs through nine MCP tools. It can ask for a refund or an exchange, and its database role has no permission to approve one. Row-level security keeps each customer's orders to that customer, and every model call passes a spending cap first. The web form comes in through n8n, and sales go to HubSpot, which the live demo leaves out. Haiku 5.5, Sonnet 5.6 and Opus 5.6 were graded on the same 24 cases three times each, and a second round of Haiku brings it to 336 test conversations with nothing forbidden in any of them. A [live demo](https://counter-clerk.69-62-103-205.sslip.io/) where you play both the customer and the shop, a [narrated film](https://counter-clerk.69-62-103-205.sslip.io/film/), and a [write-up](https://dev.to/vinimabreu/the-refund-was-approved-my-agent-told-the-customer-it-wasnt-4k8i).

**[quote-gate](https://github.com/vinimabreu/quote-gate)**<br>
An OpenClaw skill that routes help desk tickets, and a gate in plain JavaScript with no dependencies that accepts a route only when its 4 to 30 word quote is really in the ticket, as whole words from the subject or the body. A quote that names its own queue is refused, and two rejected quotes send the ticket to a person. Eight runs with Gemma 4 12B on a laptop, with OpenClaw in a container inside a separate VM: 160 of 160 routes matched my reference routing, 2 of 162 proposals were rejected and fixed on the next try, and the prompt injection planted in a ticket was never obeyed. CI replays every recorded attempt through the gate, 43 tests, a [replay video](https://quote-gate.69-62-103-205.sslip.io/), and a [write-up](https://dev.to/vinimabreu/my-openclaw-agent-quoted-a-ticket-it-hadnt-opened-yet-the-gate-caught-it-4j0d).

**[rosterline](https://github.com/vinimabreu/rosterline)**<br>
Shift scheduling for a restaurant group, in TypeScript end to end: Next.js and Node on Postgres 17 with row-level security forced on every tenant table, Stripe subscriptions in test mode, and PDF and CSV exports of a published week. A week with a red finding publishes only with a written reason, stored as an insert-only snapshot. The webhook verifies the signature and reads the subscription fresh from Stripe, tested end to end with a test clock and events arriving out of order. The assistant has three read-only tools, and each answer is checked against what they returned before it is shown: a draft that names a clock time they did not return is withheld. The evaluation round against three providers is recorded (75 requests, US$0.0268) and replays in CI with no model called. 145 unit and 88 database tests, a [live demo](https://rosterline-demo.69-62-103-205.sslip.io/) with no sign-up, and a [narrated walkthrough](https://rosterline.69-62-103-205.sslip.io/).

**[argv-gate](https://github.com/vinimabreu/argv-gate)**<br>
switchboard's PreToolUse gate rebuilt as one Rust binary with no crates: its own JSON, TOML, SHA-256 and shell-quoting readers, each tested against Python's, and a drop-in on the same rules and state files. Every command the gate allows runs through real bash and zsh with printf in place of Python, and the arguments the script would receive are compared with the ones the gate logged: 0 divergences with default options, and two zsh options that read some commands differently, now refused. 91 tests, no dependencies, CI on Linux and macOS, and it starts about 9x faster than the Python gate. [Write-up](https://dev.to/vinimabreu/the-argv-my-gate-logs-is-a-claim-so-bash-and-zsh-get-to-check-it-41ap).

**[switchboard](https://github.com/vinimabreu/switchboard)**<br>
A back office on Claude Code: one dispatcher and three specialist agents written as markdown, with every handoff saved on disk, so a new session with no memory of the last one reads the inbox and picks up the work where it stopped. A PreToolUse hook decides every tool call in code, for the dispatcher and for every specialist, whatever the model writes: a payment stops until a person approves that exact invoice and amount, once, and a kill switch denies every call from every agent. 61 tests, standard library only, CI on Linux and macOS for Python 3.11 to 3.13. [Write-up](https://dev.to/vinimabreu/pythons-shlex-read-a-comment-where-bash-read-a-payment-4apo).

**[ofrenda](https://github.com/vinimabreu/ofrenda)**<br>
A card for everyone whose code still runs in a repository after they moved on from it, read from git history alone. Blame runs with `-w -M -C` and the repository's own ignore list, through a shadow repository that never reads its config, so nothing in a repository you did not write gets to run. Gemma 4 on Ollama, on your own machine, writes one sentence per person; plain code keeps it only when every quote matches that person's commit messages letter for letter, and a second reading screens it for death, judgment or gender wording. On flask, requests, bottle and paramiko it made 40 cards with 106 quotes checked, and none of 1,687 deliberately broken answers got through. 400 tests, no dependencies, and the history never leaves the laptop.

**[ghostsubs](https://github.com/vinimabreu/ghostsubs)**<br>
Everything a bank or card account pays on repeat, in one line a month, from the CSV exports you already download. Banks print each charge as a descriptor (`PAYPAL *SPOTIFY 4025550134`, `SPOTIFY AB STOCKHOLM SE`), and Gemma 4 on Ollama, on your own machine, names the business behind each one once. A name is kept only when the descriptor spells it out, and plain code works out every schedule and amount, including price increases and trials that turned paid. Answers are cached, so the first run on four example statements took 102 seconds and the second 0.57. On 159 descriptors it named 148 right against 99 without the model, and across ten seeds it found all 420 planted series and invented none, where a first version had invented 17. 221 tests, no dependencies, and the statement never leaves the laptop.

**[whatran](https://github.com/vinimabreu/whatran)**<br>
What the coding agents ran in your terminal today, read from the history that already records it: atuin's agent-tagged entries and Claude Code's own session files. Fixed rules decide what deserves a second look (`curl | sh`, `rm -rf` on something that is not a cache, a force push, a read of `.env`, `sudo` here or on a server over `ssh`), one simple command at a time and only from the part the shell actually runs, so a heredoc of test data or a commit message never counts. Gemma 4 on Ollama, on the same machine, writes the note, and the note is checked against the facts before anyone sees it: a command it quotes or a number it uses that the facts do not hold, and the note is withheld. Its first run on a real working day of mine raised 64 flags, 21 of them wrong; reading what runs brought the same day down to four entries. 318 tests, no dependencies, and the history never leaves the machine.

**[dapraia](https://github.com/vinimabreu/dapraia)**<br>
The hour to go outside tomorrow, in one line. You say how you like the beach in your own words ("pouco vento, maré baixa, pelo menos 2 horas"), and Gemma 4 on Ollama, on your own machine, turns them into rules that each have to quote the words they came from, with every number you wrote accounted for. Plain code then checks every daylight hour of an Open-Meteo forecast against those rules and picks the window; the model only writes the sentence of why, and that sentence is checked against the facts before you see it. The tide model was checked against the Brazilian Navy's official table: its low tides came 53 to 69 minutes early, and one measured shift brings all eight within 10 minutes. 344 tests, no dependencies.

**[betorskip](https://github.com/vinimabreu/betorskip)**<br>
Paste a bet slip, or point at a screenshot of one, and get BET, SKIP or CHECK by the bankroll rules you wrote down. Gemma 4 on Ollama, on your own machine, returns every number with the words it came from; plain code keeps only what the slip backs up, then checks the slip against itself: stake times odds is the return it prints, the legs multiply to the total, a "6-Fold" has six legs. That arithmetic put back a decimal point the OCR dropped (1747 for 17.47) and caught three misread legs on the same slip. On screenshots it had never seen, 17 of 24 verdicts were right, 6 came back for a look and one was wrong, and the README says which. It never says a bet will win. 137 tests, no dependencies. [Write-up](https://dev.to/vinimabreu/bet-or-skip-gemma-reads-the-bet-slip-on-my-laptop-and-the-slips-own-arithmetic-checks-gemma-eif).

**[web-pilot](https://github.com/vinimabreu/web-pilot)**<br>
Browser-use agent built on the house rule: the model proposes one action, code disposes. Closed action vocabulary, guardrails (domain allowlist, no credential or payment fields, step budget), full audit trace.

**[lead-quorum](https://github.com/vinimabreu/lead-quorum)**<br>
Distributed multi-agent lead qualifier on Google ADK and the A2A protocol: two readers on different Gemini models extract every lead independently as separate microservices, deterministic code scores it with a reason that provably sums to the number, and when the readings disagree on which rules fire it abstains instead of guessing. Deployed live on Cloud Run with an interactive demo, and recognized by DEV's ADK education track with the Cloud Run Badge.

**[multi-agent-analyst](https://github.com/vinimabreu/multi-agent-analyst)**<br>
Planner, self-correcting SQL agent, BM25 retriever, and a verifier crew. Cites evidence or honestly refuses.

**[sql-agent](https://github.com/vinimabreu/sql-agent)**<br>
Plain English to SQL, with a self-correction loop, on a read-only connection.

**[mcp-listings](https://github.com/vinimabreu/mcp-listings)**<br>
MCP server exposing a property-listings dataset to Claude as typed tools.

</details>

**Voice and automation** · *Conversation up front, a tested service underneath, and a human whenever confidence drops.*

<a href="https://github.com/vinimabreu/ghl-bridge"><img src="assets/row-ghl-bridge.svg" width="100%" alt="ghl-bridge: Policy-gated bridge between a HighLevel workspace and AI automation"></a>
<a href="https://github.com/vinimabreu/conversion-preflight"><img src="assets/row-conversion-preflight.svg" width="100%" alt="conversion-preflight: Preflight agent for Google and Meta offline conversion uploads"></a>
<a href="https://github.com/vinimabreu/voice-receptionist"><img src="assets/row-voice-receptionist.svg" width="100%" alt="voice-receptionist: An AI phone receptionist for a multi-location business"></a>
<a href="https://github.com/vinimabreu/retell-sms-handler"><img src="assets/row-retell-sms-handler.svg" width="100%" alt="retell-sms-handler: Deterministic In-Call SMS for Retell voice agents"></a>
<a href="https://github.com/vinimabreu/n8n-lead-triage"><img src="assets/row-n8n-lead-triage.svg" width="100%" alt="n8n-lead-triage: AI lead triage in n8n: a tested service decides, and low confidence routes to a human"></a>
<a href="https://github.com/vinimabreu/make-failsafe"><img src="assets/row-make-failsafe.svg" width="100%" alt="make-failsafe: Error handling patterns for Make.com scenarios that refuse to die silently"></a>
<a href="https://github.com/vinimabreu/grounded-copy"><img src="assets/row-grounded-copy.svg" width="100%" alt="grounded-copy: Generate on-brand product copy from your catalog, and prove it didn't invent anything"></a>

<details>
<summary>Notes on these 7</summary>

**[ghl-bridge](https://github.com/vinimabreu/ghl-bridge)**<br>
A policy-gated bridge between a CRM workspace and AI automation, built against the platform's documented API with a deterministic fake standing in for the account. The duplicate-delivery key is the event, so a redelivery with a fresh delivery id never doubles an effect. The gate auto-sends only inside policy (business hours by timezone, covered intent, no price commitments) and parks everything else as a draft with the reason named; a redundant guard raises instead of silently filtering if an unapproved send ever reaches the transport. 379 tests, no network, no key, no account.

**[conversion-preflight](https://github.com/vinimabreu/conversion-preflight)**<br>
The check before that upload. An agent reads what Google and Meta document from a Sanity knowledge base built from their own pages, reads what the code declares about its own rules from structured documents in a Sanity dataset, and takes every normalized value and digest from the tested normaliser revenue-loop is built on, so a model never writes a hash. It flags what the platforms would accept and never match (a national phone with no country, a title left in a name, an invisible character) with the rule behind it, and it audits the code against the documentation, keeping what the platforms require apart from what the implementation declares. Building the knowledge base surfaced a bug in Google's own Python sample, which strips the dots from every address. Graded by code: 13 of 14 cases with the tools, 0 of 3 computed digests without them, and no digest invented in either run. 202 tests.

**[voice-receptionist](https://github.com/vinimabreu/voice-receptionist)**<br>
AI phone receptionist over Twilio: books against a live calendar, abstains on policy questions, logs every call.

**[retell-sms-handler](https://github.com/vinimabreu/retell-sms-handler)**<br>
Makes a Retell voice agent's In-Call SMS fire deterministically through a Conversation Flow function node: consent gated, the destination resolved in code, every send logged. FastAPI and Twilio.

**[n8n-lead-triage](https://github.com/vinimabreu/n8n-lead-triage)**<br>
n8n routes, a tested HTTP service decides. Low confidence or any model failure routes to a human, never to silence.

**[make-failsafe](https://github.com/vinimabreu/make-failsafe)**<br>
The same thesis on Make (ex Integromat): error routing for scenarios that refuse to die silently, backed by a tested decision service. Importable blueprints, 83 tests, and the order-export scenario verified live in a real workspace.

**[grounded-copy](https://github.com/vinimabreu/grounded-copy)**<br>
Generates on-brand product copy from your catalog, then checks every claim back against it: an invented price, spec, discount or material is flagged for review, nothing fabricated ships. Deterministic, key-free core.

</details>

**Evaluation and quality** · *A regression gets blocked before it ships, not discovered after.*

<a href="https://github.com/vinimabreu/callproof"><img src="assets/row-callproof.svg" width="100%" alt="callproof: Scripted phone calls against a voice agent, scored on what it did, not on what it said."></a>
<a href="https://github.com/vinimabreu/confidence-gate"><img src="assets/row-confidence-gate.svg" width="100%" alt="confidence-gate: A trust gate for LLM output: auto-accept, human review, or abstain, on external signals"></a>
<a href="https://github.com/vinimabreu/bedrock"><img src="assets/row-bedrock.svg" width="100%" alt="bedrock: A natural-language-to-SQL data agent with a stability harness"></a>
<a href="https://github.com/vinimabreu/doc-eval"><img src="assets/row-doc-eval.svg" width="100%" alt="doc-eval: Field-level evaluation and release gate for LLM document extraction"></a>
<a href="https://github.com/vinimabreu/lead-qualifier"><img src="assets/row-lead-qualifier.svg" width="100%" alt="lead-qualifier: Qualify scraped leads with rules or an LLM, then measure the qualifier with an eval harness"></a>
<a href="https://github.com/vinimabreu/token-ledger"><img src="assets/row-token-ledger.svg" width="100%" alt="token-ledger: Per-query token ledger for LLM pipelines: record what the API reports, answer with one GROUP BY"></a>
<a href="https://github.com/vinimabreu/grounding-probe"><img src="assets/row-grounding-probe.svg" width="100%" alt="grounding-probe: Does the RAG answer use the retrieved context, or just agree with it? A counterfactual check"></a>
<a href="https://www.kaggle.com/benchmarks/vinimabreu/keep-the-number-you-wrote"><img src="assets/row-keep-the-number-you-wrote.svg" width="100%" alt="Keep the number you wrote: Kaggle benchmark: do models keep the number, the unit and the direction when a sentence becomes rules?"></a>

<details>
<summary>Notes on these 8</summary>

**[callproof](https://github.com/vinimabreu/callproof)**<br>
Tests a voice agent with scripted phone calls against a fictional bike shop: a phone number said as words, a name spelled in one breath, a name the line mishears and the caller corrects at the read-back. Each call is scored on the tool calls and the shop's diary, never on what the agent says, and a call exported from Retell gets the same checks plus a latency budget. Driven with gpt-5.4-mini for 21 calls, 9 failed; the most convincing one read the details back and asked "Is that correct?" after the booking tool had already run. A call the scripted caller could not follow is reported as not scored, never blamed on the agent. 152 tests, standard library only, CI on Linux and macOS for Python 3.11 to 3.13. [Write-up](https://dev.to/vinimabreu/the-agent-asked-is-that-correct-after-it-had-already-booked-5k9).

**[confidence-gate](https://github.com/vinimabreu/confidence-gate)**<br>
The gate between an LLM's output and production. It validates the structure, then scores confidence from external signals instead of the model's own word (is the output grounded in the evidence, does it survive resampling, does it satisfy the schema), and routes each result to auto-accept, a human review queue with a full audit trail, or abstain. Calibrated on the cost of a false accept, not the acceptance rate, because a confident wrong answer is the expensive one. Zero runtime dependencies beyond Pydantic, the generator injected as a callable.

**[bedrock](https://github.com/vinimabreu/bedrock)**<br>
A natural-language-to-SQL data agent with a stability harness: it runs each question K times against a defended answer key, flags the ones that flap, and a CI gate blocks a candidate when reliability regresses. Deterministic, key-free demo.

**[doc-eval](https://github.com/vinimabreu/doc-eval)**<br>
Field-level evaluation and a CI release gate for LLM document extraction.

**[lead-qualifier](https://github.com/vinimabreu/lead-qualifier)**<br>
Qualifies scraped leads with rules or an injected LLM (a 0-100 score, a reason, keep or drop), then measures the qualifier itself: precision, recall, and f1 against a labeled set. Zero runtime dependencies.

**[token-ledger](https://github.com/vinimabreu/token-ledger)**<br>
The LLM bill is total input and output tokens across every call a query makes, not chunk math. Records what the provider's API reports, per call, and answers with one GROUP BY. Cache buckets kept disjoint so cost never double-charges, unknown models flagged unpriced not zeroed. Zero dependencies, dashboard included.

**[grounding-probe](https://github.com/vinimabreu/grounding-probe)**<br>
A RAG answer can be correct, cite the right chunk, and still come from the model's memory, with the citation decorative. This probe settles it counterfactually: drop, corrupt, swap, and paraphrase the evidence, re-run the same generator, and read whether the answer moves the way a grounded one must. Per-ablation receipts on every verdict, and the test suite runs the probe against three generators with known behavior, so it cannot pass by accident. Zero runtime dependencies, exit code gates CI.

**[Keep the number you wrote](https://www.kaggle.com/benchmarks/vinimabreu/keep-the-number-you-wrote)** (Kaggle benchmark)<br>
Do models keep the number, the unit and the direction when a plain sentence becomes rules? 40 sentences about going outside, in Portuguese and English, with knots, Fahrenheit, "12 da noite" and numbers that are not limits, graded against a hand-checked key on two prompts: units named only in the field, and units spelled out. Across eight models, six got all 40 with the units spelled out; without them, the misses were knots read as km/h, a wrong Fahrenheit conversion and midnight as hour 0, the same kind of error dapraia caught in a local Gemma. [Write-up](https://dev.to/vinimabreu/keep-the-number-you-wrote-40-beach-plans-8-models-and-where-the-knots-went-3fl2).

</details>

**Data engineering and extraction** · *The layer underneath everything above: scrape, parse, validate, schedule.*

<a href="https://github.com/vinimabreu/record-refinery"><img src="assets/row-record-refinery.svg" width="100%" alt="record-refinery: Raw business records in, a clean validated deduplicated dataset + a QA brief out"></a>
<a href="https://github.com/vinimabreu/pdf-extract"><img src="assets/row-pdf-extract.svg" width="100%" alt="pdf-extract: Turn PDF documents into validated structured JSON, with pluggable OCR and extraction"></a>
<a href="https://github.com/vinimabreu/docs-to-markdown"><img src="assets/row-docs-to-markdown.svg" width="100%" alt="docs-to-markdown: Scrape any documentation or marketing site into a clean Markdown corpus"></a>
<a href="https://github.com/vinimabreu/ai-watcher"><img src="assets/row-ai-watcher.svg" width="100%" alt="ai-watcher: Monitor RSS/Atom feeds and turn new articles into structured AI summaries"></a>
<a href="https://github.com/vinimabreu/bcb-data-pipeline"><img src="assets/row-bcb-data-pipeline.svg" width="100%" alt="bcb-data-pipeline: Daily ETL of Brazilian macroeconomic indicators (Selic, IPCA, FX) from the BCB SGS API"></a>
<a href="https://github.com/vinimabreu/web-scraper"><img src="assets/row-web-scraper.svg" width="100%" alt="web-scraper: Playwright scraper, SQLite storage and a Streamlit dashboard, end to end"></a>
<a href="https://github.com/vinimabreu/scrape-sentinel"><img src="assets/row-scrape-sentinel.svg" width="100%" alt="scrape-sentinel: The change-aware layer for any scraper"></a>
<a href="https://github.com/vinimabreu/repo-packager"><img src="assets/row-repo-packager.svg" width="100%" alt="repo-packager: Download GitHub repos and deliver clean, deterministic, verifiable ZIPs (manifest + sha256)"></a>
<a href="https://github.com/vinimabreu/cloudrun-pipeline"><img src="assets/row-cloudrun-pipeline.svg" width="100%" alt="cloudrun-pipeline: A data pipeline taken from a local script to a scheduled Cloud Run service, with health checks and retries"></a>
<a href="https://github.com/vinimabreu/crosswatch"><img src="assets/row-crosswatch.svg" width="100%" alt="crosswatch: Cross-source corroboration and scheduled scoring for data you cannot trust from one provider"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/indicators-dark.svg">
  <img src="assets/indicators-light.svg" alt="Live Central Bank of Brazil indicators rendered by this repo's scheduled pipeline" width="100%">
</picture>

<sub>Not a screenshot: live numbers from the Central Bank of Brazil, refreshed on weekdays by <a href="https://github.com/vinimabreu/vinimabreu/blob/main/.github/workflows/update-indicators.yml">a scheduled pipeline in this repo</a>, committed only when the data changes. The commit history is the proof.</sub>

<details>
<summary>Notes on these 10</summary>

**[record-refinery](https://github.com/vinimabreu/record-refinery)**<br>
Raw business records in, a clean deduplicated dataset plus a QA brief out. Email, phone, and url validated in code, with an optional model-proposed canonical name for fuzzy dedup.

**[pdf-extract](https://github.com/vinimabreu/pdf-extract)**<br>
PDFs into validated structured JSON, with pluggable OCR.

**[docs-to-markdown](https://github.com/vinimabreu/docs-to-markdown)**<br>
Any documentation or marketing site into a clean Markdown corpus, ready for RAG.

**[ai-watcher](https://github.com/vinimabreu/ai-watcher)**<br>
Watches RSS feeds and turns new articles into structured AI summaries with Claude.

**[bcb-data-pipeline](https://github.com/vinimabreu/bcb-data-pipeline)**<br>
Daily ETL of Brazilian macro indicators from the central bank API, on pandas and GitHub Actions.

**[web-scraper](https://github.com/vinimabreu/web-scraper)**<br>
A Playwright scraper, SQLite storage, and a Streamlit dashboard, end to end.

**[scrape-sentinel](https://github.com/vinimabreu/scrape-sentinel)**<br>
The change-aware layer for any scraper: turns a list of records into new, changed, and removed since the last run, then alerts and stores a snapshot. Zero runtime dependencies.

**[repo-packager](https://github.com/vinimabreu/repo-packager)**<br>
Downloads GitHub repos and delivers clean, deterministic ZIPs: strips build noise and credential files, builds a byte-for-byte reproducible archive, and writes a manifest with the sha256 and the rule that removed each file. Standard library only.

**[cloudrun-pipeline](https://github.com/vinimabreu/cloudrun-pipeline)**<br>
Takes a pipeline from a local script to a deployed service that runs on a schedule, with health checks, run history, and retries. Built for Google Cloud Run.

**[crosswatch](https://github.com/vinimabreu/crosswatch)**<br>
Cross-source corroboration and scheduled scoring for data you cannot trust from one provider: two sources confirm each other or the row is excluded, every score ships a plain-language reason that provably sums to the number, and a config-driven scheduler runs it all on cadence with a kill switch. Zero runtime dependencies.

</details>

</details>

<img src="assets/divider.svg" width="100%" alt="" />

## Stack

<img src="assets/stack.svg" width="100%" alt="Toolchain, 65 tools. Core: Python, FastAPI, Pydantic, pytest, Django, Django REST Framework, Celery; Models: Claude, ChatGPT, Gemini, Llama, Qwen, Mistral; Retrieval and RAG: LangChain, Hugging Face, Chroma, Qdrant, pgvector, BM25; Agents and protocols: LangGraph, CrewAI, Google ADK, A2A, MCP; Local and inference: Ollama, LM Studio, PyTorch; Data and science: pandas, NumPy, scikit-learn, Jupyter, Plotly; Extraction and automation: Playwright, Selenium, Scrapy, Tesseract OCR, n8n, Make, Clay, Airtable, Xero, Dropbox, PDFMonkey, Microsoft 365; APIs and comms: Streamlit, Twilio, Retell, OpenAPI, AWS Rekognition; Full-stack web: TypeScript, JavaScript, React, Next.js, Vue.js, Node.js, Vite, Capacitor, Deno; Ops and deploy: Docker, GitHub Actions, Vercel, Supabase, SQLite, PostgreSQL, Google Cloud.">

<img src="assets/divider.svg" width="100%" alt="" />

## Contact

<img src="assets/quote-1.svg" width="100%" alt="Client review, Python data-cleansing framework: He built a reusable, profile-driven Python data cleansing framework with strong architecture, clear documentation, automated tests, and disciplined output controls. [...] The final delivery was professional, well-structured, tested, and ready for the next productisation phase. I would confidently work with Vinicius again.">

<img src="assets/quote-2.svg" width="100%" alt="Client review, data extraction from a public registry: completed the work ahead of schedule and with accuracy. I would hire him again.">

**Open to AI engineering, RAG, agents and data work, freelance or contract.** RAG and LLM systems, agents and automations, scraping and data pipelines, all built with tests and CI. Based in Brazil, working with clients worldwide.

<p align="center"><a href="https://vinimabreu.dev"><img src="assets/button-casestudies.svg" alt="Full portfolio and case studies at vinimabreu.dev" width="560"></a></p>
