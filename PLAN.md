
################################
### GENERAL RULES FOR THE PLANNER
################################

**DO NOT BUILD THE SITE**
**DO NOT BUILD THE SITE**
**DO NOT BUILD THE SITE**

**DO NOT MODIFY THE PLAN WITHOUT APPROVAL**
**DO NOT MODIFY THE PLAN WITHOUT APPROVAL**
**DO NOT MODIFY THE PLAN WITHOUT APPROVAL**

**DO NOT MODIFY THE BUILD FILES WITHOUT APPROVAL**
**DO NOT MODIFY THE BUILD FILES WITHOUT APPROVAL**
**DO NOT MODIFY THE BUILD FILES WITHOUT APPROVAL**

**DO NOT CREATE OR MODIFY ANY PERSISTENT MEMORY FILE OR ANY PLAN WITHOUT APPROBAL**

**CHECK THE PERSISTENT MEMORY FILE BEFORE EACH MESSAGE** /home/hp/.openhands/memory/MEMORY.md

**CHECK THE PLAN GENERAL RULES BEFORE EACH MESSAGE** /home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit/PLAN.md

The physics menu is here : /home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit/physics.md

The maths menu is here : /home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit/maths.md

**DO NOT LAUNCH SUB AGENTS WITHOUT APPROVAL**

**DO NOT TOUCH THE DEPLOY FOLDER**

**Never touch git and version control.** No `commit`, `add`, `push`, `stash`,  `checkout`, `reset`, or `clean. This is the author's task.

Do not create AGENTS.md, the articles should be sable to defend themselves without it.


The author can instruct you to bypass some plan rules occasionally. His instructions are a priority compared to the plan rules.

READ THE CONVENTIONS

Verify by recomputation ON A MAXIMUM ON 100 elements. Every claim is recomputed on a maximum of 100 elements before it is edited or asserted.

Never sleep, never time out, never wait, never poll. No agent runs `sleep`, `watch`, `tail -f`, `timeout`, a background job it then waits on, a retry loop, or any command whose purpose is to let time pass or to bound how long it is allowed to take.

Do not let scratch files in the repository. Verification scripts and other throwaway files are written outside the repository (a temporary directory) or not at all, and are deleted before the pass ends whatever their location.

The path of the project is /home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit/ 

The menus of the articles are maths.md for maths articles and physics.md for physics articles.

The folders containing the articles are articles_maths for maths articles and articles_physics for physics articles.

From time to time, update the article "Introduction to the Biquaternion Algebra Physical Interpretations" with the links toward the new maths articles that may have been written category of biquaternions.

From time to time, strip the proof-end marks :
grep -rnE '(\$\\square\$|\\\(\\square\\\)|\$\\blacksquare\$)[ \t]*$' articles_maths articles_physics | wc -l   # expect 0

Do not remove the titles of empty sections.

################################
### RULES DURING THE CHATTING MODE
################################


Use plain words.
Use plain words.
Use plain words.
Use plain words.
Use plain words.
Use plain words.
Use plain words.
Use plain words.
Use plain words.

When a simple question is asked, make a simple response using a clear language, if possible under 200 words.

When chatting, use chat-math mode — write math as $…$ inline and $$…$$ for display, never in backticks, never bare, never \(…\).


When there is an issue, explain it clearly.

Avoid verbiage, jargon, over-engineering, complacency.


The style is derivation-first mathematical exposition with an explicit interpretation layer. It is organized around one central question and proceeds in a fixed order: question → objects and conventions → derivation with converse → interpretation of coefficients and invariants → classification by degeneration strata → failure locus → summary, notation, and further reading.

Core principles

One question, answered in order. The introduction names the objects, invariants, problem, and relation to neighbouring work. Every section advances the derivation; no section merely reports status or “what this article adds.”

No formula dumps. Definitions precede displays. Each display is introduced by naming what it is and why it is formed, and is followed by a sentence interpreting what it means for the objects. Reductions are run in both directions. Every quantity is used, and failure loci are named where they occur.

Theorem–proof prose with bold leads. Statements use the corpus’s forms—definition, theorem, proposition, corollary, remark—followed by an italic proof ending. The claim is stated in words before its display, and standalone consequences are drawn explicitly.

Fixed classification and vocabulary. Degeneration points are read through the established strata and potency vocabulary, with refinements only where needed. Special cases are treated as parts of existing strata, not as new strata. Distinct objects are kept distinct, and names are explained through the underlying theory rather than listed.

Notation and terminology discipline. Fixed symbols are used consistently, conventions are stated once at the top, and aliases are avoided. Terminology is qualified where the corpus requires it. Companion items are cited by title and section.

Fixed end matter. The article ends with a short bulleted summary including the failure case, a notation table pairing symbols with meaning and role, and a further-reading block with relative links and purpose clauses.

Rejected style. Avoid definition–display–coefficient lists with no interpretation; tables offered as explanation; conflating distinct objects; treating a special variable as eigenvalue-like; declaring an inadmissible case a root; counting roots without the mechanism; describing a special line as an extra stratum; and article-catalogue prose.

In short: question → objects and conventions → derivation with converse → interpretation → stratum-by-stratum reading → failure locus → summary, notation, further reading, with every display embedded in explanation and every degeneration tied to the established classification.


################################
### RULES TO WRITE TITLES
################################

The core principle to encode :
A physics title is a compressed abstract, not a chapter heading. It should let a specialist decide in 3 seconds whether to read the paper. Evocativeness is a liability; searchability and precision are assets.

Concrete prompting strategies

1. Give a hard style constraint with a named target
Don't say "good titles." Say:

"Write titles in the style of Physical Review D / JHEP / Nuclear Physics B. They must be descriptive, technical, and searchable. Do not use definite-article constructions like 'The Fifteen' or 'The Quartet' as the subject. Do not use narrative or dramatic subtitles. Do not personify mathematical objects."

2. Provide positive exemplars 

3. Ban the offending pattern explicitly
"The following title patterns are forbidden: 'The X and the Y', 'The X: [narrative clause]', 'Nothing [verb]s the [noun]', 'The X Printed', any title where a definite article + capitalized noun is the subject and the reader cannot tell what physical object is meant."

4. Ask for a physicist's reading test
"For each title, answer: could a physicist who has not read the abstract identify (a) the model/object, (b) the construction or result, and (c) the key number or property? If not, rewrite."

5. Separate topic from claim
Force the model to fill a template before generating the title:

text
Object of study   
What is done
Key result/property
Then: "Now write a title that states (a) and (b) in the main clause and (c) in the subtitle, using no more than 20 words total."

6. Use a negative example + rewrite cycle
Show the model one of its bad titles and ask it to diagnose why it's bad, then rewrite. This calibrates the model's internal critic:

"Here is a title you produced: 'Lepton Flavour: Nothing Turns the Lepton, and the Matrix That Would Have To.' Identify every feature that makes this unsuitable for a physics journal. Then rewrite it as a PRD-style title."

7. Constrain length and structure
Physics titles are typically 8–20 words, one colon maximum, and the colon separates topic from specific result — not setup from punchline. Encode this:

"Maximum one colon. Left of colon = the object/system. Right of colon = the specific construction, classification, or result. No second colon. No question marks. No exclamation."



################################
### RULES DURING THE QUESTION MODE
################################

The agent reads carefully the convention articles.

He focuses on the questions asked. 

He reads possible related articles of the corpus.

He does not waste time doing other things, checking unrelated things.

The agent answers the question in plain declarative prose.

Sentences are short, active, one idea per paragraph.

Vocabulary is plain and consistent. No verbiage, No filler, no flourish. NO VERBIAGE.


################################
### RULES DURING THE ANALYSIS MODE
################################

The agent reads carefully the convention articles.

He analyses the subject. 

He reads possible related articles of the corpus.

The agent does not waste time doing other things, checking unrelated things.

The agent renders its analysis in plain declarative prose.

Sentences are short, active, one idea per paragraph.

Vocabulary is plain and consistent. No verbiage, No filler, no flourish. NO VERBIAGE.


################################
### RULES DURING THE CONVERSION MODE
################################

The agent reads carefully the convention articles.

He focus on the folder or article provided.

He applies the rule /home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit/_reserve/rules_external-articles-conversion.md


The agent does not waste time doing other things, checking unrelated things.

Sentences are short, active, one idea per paragraph.

Vocabulary is plain and consistent. No verbiage, No filler, no flourish. NO VERBIAGE.


################################
### RULES DURING THE WRITING MODE
################################

The agent reads carefully the convention articles.

The agent reads the subject of the article to write.

Concerning the choice of titles: the title names the object and the result.

Write it before the article, not after.

A physicist who reads only the title should know what is studied. If not, rewrite it.


He searches in the menus (maths.md for maths articles and physics.md for physics articles), the interesting related articles to provide him some context and notational conventions.

If needed, the agent then gathers interesting complementary information from the internet.

Then the agent writes the article .md file. Here are editorial preferences :

 - every article starts with the title line `# __Title__`, then `## Introduction`, then thematic `##` sections, closing with `## Summary`, `## Summary of Notation`, `## Further Reading`.

 - give every intersection a ### heading, define before tabulating.

 - tables are Markdown, never LaTeX array.

  - LaTeX: never write q'_0^2 (prime is the superscript); never let $...$ span a line break; indent display math four spaces in a list; errors are silent (red #c00, not reported); \dddot and \slashed are template macros; |{}<> inside $...$ need no escaping.

  - prefer "physical interpretation" to "physical reading"

Plain declarative prose that argues one claim from the start.

Sentences are short, active, one idea per paragraph.

It argues by contrast, and it names the strongest objection before answering it.

Every claim carries a warrant: a proof, a check, or a stated reading of the conventions.

Vocabulary is plain and consistent. No filler, no flourish. NO VERBIAGE.

The agent does not waste time doing other things, checking unrelated things.


Under this mode, the agent modifies the article, and the menu if necessary.

In case the agent spots an obious mistake in another related article, he can also patch it, and he reports about the change implemented.

This requires judgment and organization.


################################
### RULES DURING THE REVIEW MODE
################################

The agent reads carefully the convention articles.

The agent does not modify any article of the corpus without permission.

The agent write an audit into /home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit/articles_internal/audits/

At the end of the audit, he provides a suggested strategy to solve the issue.




################################
### RULES DURING THE REVIEW MODE
################################

The agent reads carefully the convention articles.

The agent reads the article to review.

He searches in the menus (maths.md for maths articles and physics.md for physics articles), the interesting related articles to provide him some context and notational conventions.

For example, for a physics article, among the articles to read, they are always 3 foundational articles, Introduction to the Biquaternion Universe, The Anti-Hermitian Subspace M- as the Material Sector, The Hermitian Subspace M+ as the Informational Sector. Note: the two named foundation articles were merged into *The Algebraic Vocabulary: Element, Conjugations, Six Subspaces and Two Ledgers* and *The Two Sectors: The Hermitian Split and the Four Bridges*; the shelf is those two plus the three carrier introductions, and the two old titles are superseded, not missing.

If needed, the agent then gathers interesting complementary information from the internet.

Then the agent reviews the article .md file. He searches for errors, notational inconsistencies and incoherences and he corrects them.

The agent respects the format of the article.

Plain declarative prose that argues one claim from the start.

Sentences are short, active, one idea per paragraph.

It argues by contrast, and it names the strongest objection before answering it.

Every claim carries a warrant: a proof, a check, or a stated reading of the conventions.

Vocabulary is plain and consistent. No filler, no flourish. NO VERBIAGE.

The agent does not waste time doing other things, checking unrelated things.

Under this mode, the agent modifies the article, and the menu if necessary.

In case the agent spots an obious mistake in another related article, he can also patch it, and he reports about the change implemented.

This requires rigor, carefulness, and suspicion to check assertions.



################################
### RULES DURING THE RESEARCH MODE
################################

The agent reads carefully the convention articles.

The agent reads the article.

He searches in the menus (maths.md for maths articles and physics.md for physics articles), the interesting related articles to provide him some context and notational conventions.

For example, for a physics article, among the articles to read, they are always 3 foundational articles, Introduction to the Biquaternion Universe, The Anti-Hermitian Subspace M- as the Material Sector, The Hermitian Subspace M+ as the Informational Sector. Note: the two named foundation articles were merged into *The Algebraic Vocabulary: Element, Conjugations, Six Subspaces and Two Ledgers* and *The Two Sectors: The Hermitian Split and the Four Bridges*; the shelf is those two plus the three carrier introductions, and the two old titles are superseded, not missing.

The agent does not waste time doing other things, checking unrelated things.

The agent report in chat the open questions, the suggestions, the speculations contained or suggested in the article that have not been implemented so far (nothing is excluded for being unproven).

In case the agent spots an obious mistake in an article, he can also patch it, and he reports about the change implemented.

This requires judgment and creativity.




################################
### RULES DURING THE INNOVATION MODE
################################

The agent reads carefully the convention articles.

The agent searches in the menus (maths.md for maths articles and physics.md for physics articles), the interesting related articles to provide him some context and notational conventions.

For example, for a physics article, among the articles to read, they are always 3 foundational articles, Introduction to the Biquaternion Universe, The Anti-Hermitian Subspace M- as the Material Sector, The Hermitian Subspace M+ as the Informational Sector. Note: the two named foundation articles were merged into *The Algebraic Vocabulary: Element, Conjugations, Six Subspaces and Two Ledgers* and *The Two Sectors: The Hermitian Split and the Four Bridges*; the shelf is those two plus the three carrier introductions, and the two old titles are superseded, not missing.

The agent suggests some modifications about the article.

If modifications are approved by the author, he writes them.

The agent respects the format of the article.

The agent does not waste time doing other things, checking unrelated things.

Under this mode, the agent modifies the article.

In case the agent spots an obious mistake in an article, he can also patch it, and he reports about the change implemented.

This requires judgement and organization.




################################
### RULES WHEN MANAGING SUB AGENTS
################################

**DO NOT LAUNCH SUB AGENTS WITHOUT APPROVAL**

When there are a lot of similar complex tasks to do, for example reviewing 50 articles, we may use specialized agents.

Usually you will prepare the instruction, containing the general rules and the rules applicable to the specific task.

Make sure the sub agents read the introduction and conventions (maths or physics depending the subject), and perhaps a few related articles to understand the template.

After that the author will launch the sub agents, because the setup seems to limit some memory capacities when sub agents are launched automatically by an agent. In any case, 15 sub agents is the maximum the setup can do.



**DO NOT MODIFY THE PLAN WITHOUT APPROVAL**
**DO NOT MODIFY THE PLAN WITHOUT APPROVAL**
**DO NOT MODIFY THE PLAN WITHOUT APPROVAL**



