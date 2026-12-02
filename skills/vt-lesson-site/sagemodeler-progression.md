# SageModeler Progression for Biology 2026-27

Plan written 2026-11-21 for Katherine von Duyke. Where this file and [sagemodeler-challenges-by-lesson.md](sagemodeler-challenges-by-lesson.md) differ, the challenges file wins (Katherine, 2026-11-28).

**Status: plan; route decided 2026-11-21.** Starter models reach students by
share link, for now, and students turn in a screen capture (see The decision).
Nothing is built, changed or shared yet. Do not build starter models, change
lesson pages, create the Drive folder or share anything until Katherine says
yes to that step.

This plan puts SageModeler work in 11 of the remaining Biology cycles, 10
models and one data-only cycle, from Cycle 09 to the Cycle 20 capstone,
climbing from static models with the whole model given to dynamic models
students build from a blank page.

Her goal, in her words: "the more that's in place, the less of a challenge it
is for students", moving "from a model to a static equilibrium to a dynamic
equilibrium", then "a data table", a graph "and then a place to explain their
graph", which she called "some modeling, that mentality, and then, you know,
baby data science".

## The decision: share link for now, decided November 21

Katherine's words: "lets use the link for now. Then they should be able to screen capture their model to turn in."

- **Starter models:** each cycle's starter model reaches students as a SageModeler share link on the lesson page and in a new Sage modeling column on the class site's table of contents. Each student gets their own copy with one click and no sign-in [inferred; the first build step tests it]. Her Red Clay Sage Modeling Drive folder stays private as the master archive.
- **Turn-in:** students take a screen capture of their model with the simulation running, with the table or graph in view where the lesson has one, and add it to the lesson page's photo box, the one Cycle 09 Day 3 already has under "Or add a screenshot of your model with the simulation running." The capture is saved with the student's lesson record in her Red Clay lesson script, not in Concord's servers or a Drive folder. A share link to the student's own model becomes optional.
- **For now:** the two routes not chosen were the Drive folder shared view-only and the .sagemod file attached in Schoology. Either can replace the share link later without changing the turn-in.

The first build step is still a two-account test of one starter model, Cycle 10, before anything goes into a lesson page.

## What SageModeler actually does

Concord's own Help page confirms the three settings, the image search, data
recording, tables, graphs and saving. Two parts are not documented for
SageModeler itself and are marked inferred: that a share link opens as each
student's own editable copy, and that students can save to a Red Clay Google
Drive.

| Feature | What Concord's pages say | Seen or inferred |
| --- | --- | --- |
| Three model types | Getting Started names them "Diagramming", "Static equilibrium modeling" and "Dynamic time-based modeling". A new document opens as static equilibrium. Change the type in the model settings inspector, the gear icon on the right side of the canvas, "from model diagram to static equilibrium model, to dynamic time-based model". | Seen, Help and Getting Started |
| Running | Static and dynamic both run with SIMULATE, upper right. Dynamic adds a steps setting, the number of time steps the model calculates. | Seen, Help |
| Collectors and transfers | Only in dynamic models. A collector is a variable that "remembers" its previous value, so it accumulates; a "transferred to" link between two collectors moves an amount each step, controlled by a valve. These are SageModeler's names for a stock and a flow, her tank-and-fill beat. | Seen, Help and Getting Started |
| Images from the internet | Drag New Image onto the canvas, then search, paste a URL or add one from the device. Image Search looks in public-domain pictures on openclipart.org. Images need an internet connection. | Seen, Help and Quick Intro |
| Data collection | Static: "Record 1 data point" or "Record data stream", which records every variable as the student moves an input slider. Dynamic: Record saves every variable at every step. The + beside Experiment numbers each run, so runs can be compared. | Seen, Help and Quick Intro |
| Table and graph | SageModeler runs inside CODAP, Concord's data tool for students. The Tables button makes a table; the Graph button or the graph icon on a variable makes a graph, and students drag column names to the axes. CSV files can be imported. | Seen, Help and Quick Intro |
| Writing an explanation | A Text button adds a text box to the document. | Seen, Help |
| Numbers | Semi-quantitative only: "The model output will show trends but not specific numbers" and students cannot write equations. | Seen, Help |
| Saving | File menu, Save, then Google Drive or Local File, as a .sagemod file. "You don't need to log in"; Google Drive saving needs a Google account and permission for SageModeler to read and write its own files. | Seen, Help |
| Sharing | File menu, Share, Get link, Enable sharing. Update shared view changes what that link shows. There is also an embed code for web pages. | Seen, Help |
| A share link opens as the student's own copy | A Concord staff answer on the CODAP forum, May 2023, says a CODAP share link gives "a new copy of the document to play with and modify", with sharing turned off until the student turns it on. SageModeler's Help does not say this. | Inferred for SageModeler, because it runs in CODAP and uses the same Share menu |
| Seeing student work | Teachers either use Concord's class accounts on learn.concord.org, or "your students can create share links to send to you". | Seen, Help |

[Not checked from the sandbox; test before building: whether a starter share
link opens editable for a student who is not signed in, and whether the
district lets SageModeler reach student Red Clay Google Drives.]

Sources: [Help](https://sagemodeler.concord.org/help/index.html),
[Getting Started](https://sagemodeler.concord.org/getting-started/index.html),
[Quick Intro](https://building-models-resources.concord.org/SageIntro/sageIntro-v5_01.html),
[Example models](https://sagemodeler.concord.org/example-models/index.html),
[CODAP forum reply on shared documents](https://codap.concord.org/forums/reply/7656).

## The progression, cycle by cycle

The climb has two parts that rise together, one step at a time: what the
starter model already holds, which shrinks, and what students do with the
data, which grows. Rows follow the agenda's teaching order and dates, which
the Agenda 26-27 CLEAN sheet marks provisional after November 6. Each critical
aspect is quoted from that cycle's VT Questions Teaching Notes doc.

### The two ladders

What the starter holds, from most to least:

1. **Whole model:** every variable and link is placed; students set each link's relationship.
2. **Variables placed:** students draw the links and set them.
3. **Some variables:** students add the missing variables, then link them.
4. **Picture and question:** a phenomenon image and a question; students choose the variables.
5. **Blank:** students build from the phenomenon alone.

[The research name for this is faded scaffolding; the worked-out version is
van Merriënboer's completion strategy, from cognitive load theory: learners
first complete partly built solutions, and the built part shrinks as they gain
skill.]

What students do with the data, in the order she gave: run the simulation and
read it; record data into a table; make a graph from the table; explain the
graph. Later steps add comparing two experiments, and comparing the model's
graph with real class data.

[On terms: SageModeler's settings are named diagram, static equilibrium and
dynamic time-based. Dynamic equilibrium is a separate idea from biology and
chemistry: a collector's inflow equals its outflow, so the level holds steady
while material keeps moving. A dynamic time-based model can show a dynamic
equilibrium; Cycle 15b is where students would see one. Directions use
SageModeler's names so they match the screen.]

### The rows

| Cycle and dates | Critical aspect | SageModeler setting | Starter holds | Students add | Data step |
| --- | --- | --- | --- | --- | --- |
| 00 Introduction to Static Modeling, Nov 16 to 20 | Concord's five-day unit: "Read every arrow with one question: more or less?" | Static | Concord's heat-on-a-bus model | Concord's six activities | Record Continuously, capture the graph; done |
| 08 Cells and Organelles, Day 5 | As built in the Cycle 08 test copy | Static | As built | As built | Run and read |
| 09 Cell Membrane and Transport, Nov 30 to Dec 11, Day 3 | Built in the test copy | Static | Blank app; the directions name the three core variables | Links and their directions from lab evidence, then the habitat variable, Evaporation of the puddle | Run and read; share link turned in [suggest no change] |
| 10 Enzymes, Dec 14 to 18 | "Suitable active site and conditions" | Static | Whole model: Temperature, pH, Fit of the active site, Reaction rate | Each link's relationship, including a custom curve for temperature, which rises and then falls | First data table: Record data stream while moving the temperature slider; compare the table's pattern with the paper-rise lab rise times |
| 06 Cellular Respiration, reused deck, Jan 4 to 8 | Reused week | None | None | None | None [a rest week between steps] |
| 11 Cell Cycle to Cancer, Jan 11 to 20 | "conditions control progression"; "cellular growth can disrupt tissue function" | First dynamic | Whole model: Number of cells as a collector, with division flowing in and cell death flowing out | Checkpoint function and DNA damage, linked to the division rate | First graph: Number of cells over time; two experiments, checkpoints working and failing |
| Asexual and Sexual Reproduction, Jan 27 to 29 | Uses the Cycle 11 deck | None | None | None | None |
| 16a Stem Cells, Feb 1 to 3 | "Shared DNA, different activity"; "Potential is restricted" | Dynamic | Variables placed: Stem cells and Differentiated cells as collectors, no transfer between them | The transfer, differentiation, and the self-renewal link | Graph both collectors over time; first written explanation of a graph, in claim, evidence, reasoning form |
| 13 Mendelian Genetics, Feb 8 to Mar 3 | "One allele per parent creates probabilities" | No model; data only | The class coin-flip gamete counts, imported as a CSV file | The graph | Graph Share bb for each group; compare the class total’s Share bb with 0.25, the Punnett-square prediction [SageModeler cannot model chance, so this cycle is the data half alone] |
| 14 DNA Structure and Replication, Mar 8 to 17 | "Each copy retains one parental strand" | Dynamic, first feedback loop | Some variables: DNA molecules as a collector and a picture of the replication fork | Replication as an inflow, and the link from the number of molecules back to the replication rate | Graph doubling over time; explain why the curve bends upward |
| 12 Meiosis, Mar 22 to 24 | "Variation comes from rearranging allele combinations" | Static | Picture and question | Their own variables, such as chromosome pairs, crossing over and possible combinations | Data stream, table, graph, explanation [lighter on purpose: the notes say this deck has no stock-and-flow, and spring break follows] |
| 15a Genes and Chromosomes, Apr 5 to 7 | "A chromosome carries many genes" | None | None | None | None [a rest week] |
| 15b Protein Synthesis, Apr 12 to 16 | "Transcription makes a message" | Dynamic | Picture and question | mRNA as a collector with transcription in and breakdown out; Protein as a second collector fed by translation | Find the dynamic equilibrium: graph mRNA over time until it levels off, then explain why it levels off while transcription continues |
| 16b, 16c, 16d | No dated row on the agenda | None | None | None | None |
| 17 Darwin and Evidence, Apr 26 to May 7 | "Independent evidence agrees" | None | None | None | None [an evidence cycle with little that rises or falls; suggest a rest] |
| 18 Natural Selection, May 10 to 21 | "The environment decides which traits survive" | Dynamic | Blank, with the peppered moth picture | Light moths and Dark moths as collectors, births in and predation out, Bark color linked to predation | Compare the model's graph with the class's peppered-moth game counts imported as a CSV file; explain where model and data agree and differ |
| 19 Speciation, May 24 to 26 | "Reduced gene flow permits divergence" | Dynamic | Blank | Number of species, with speciation in and extinction out | Two experiments: extinction slower and faster than speciation; explain the closing what-if with the graph |
| 20 Human Impact Capstone, Jun 2 to 9 | "Compare the stock and all flows" | Dynamic, capstone | Blank | One system of the student's choice from the deck: forest, lake, aquifer, invasive species or nutrient runoff | Full run: model, two experiments, table, graph, claim-evidence-reasoning explanation, then a proposed solution tested in the model |

[Three challenges to the plan, for Katherine to settle. First, the genetics run
from Cycle 13 to 15a has little that accumulates over time, so it gets a
data-only cycle and two rest weeks rather than forced models; her decision
rules for the tank-and-fill beat point the same way. Second, Cycles 18, 19 and
20 already embed her own Tank Models; SageModeler there replaces watching a
tank with building one, but doubles the modeling in those decks unless the Tank
Model slide becomes the starter's picture. Third, Cycle 10 targets critical
aspect 2 only, because "Lower barrier, same reaction" is about activation
energy, which a semi-quantitative model shows poorly.]

## File setup

Decided November 21: each cycle's starter model reaches students
as a SageModeler share link printed on the lesson page and in a new
table-of-contents column, with the .sagemod file kept in her Red Clay Sage
Modeling folder as the master copy. Students save their own copy and turn in a screen capture of it through the lesson page's photo box, which Cycle 09 already uses.

### Where starter models live

- **Master copy:** a Red Clay Drive folder named Sage Modeling, owned by her and shared with no one, one file per cycle named like `Cycle 10 Enzymes Starter Model.sagemod`. No parentheses in names. Archive and backup, not the student route.
- **Student route:** the share link made from that model, File, Share, Get link. Every student who opens it gets their own copy [inferred], so no student can change the master or see another student's work.
- **Changing a starter after it is out:** fix the model, then Update shared view. Students who already opened it keep the copy they have [inferred].

### How the lesson pages and the class site reach them

- **Lesson page:** the model page in each cycle, like Cycle 09 Day 3, opens the starter link instead of the blank app, in a new tab, with the same directions it has now.
- **Table of contents:** the class site's front page (`index_` in the Apps Script) is now a list of lessons with their days under each. The new column means turning it into a table with a Sage modeling column, filled from a new field per lesson in the bundle's `manifest.json`. That is a small script change, so it rides with the next script release she approves, like the lock fix.
- **Schoology:** the same link, or the .sagemod file, can be attached to the Schoology assignment as a second door. [Suggest one door, the lesson page, plus the table-of-contents column, so students are not choosing between copies.]

### How students save and turn in

1. Open the starter link from the lesson page. No sign-in is needed.
2. Build, simulate, record data, make the graph and write the explanation in a text box.
3. Save: File, Save, Google Drive or Local File. Google Drive keeps the model in their own Red Clay Drive for the next cycle's build [needs the district test].
4. Turn in: take a screen capture of the model with the simulation running, with the table or graph in view where the lesson has one, and add it to the photo box on the lesson page. On a Chromebook, Ctrl and the Show windows key capture the whole screen, and Ctrl, Shift and Show windows capture part of it; on Windows, Windows, Shift and S; on a Mac, Command, Shift and 4. [Which devices students use is not in the files I read.]
5. Optional: File, Share, Get link, then paste the link in the lesson page's link box, as Cycle 09 Day 3 does now.

### Tradeoffs

| Route for starters | What it gives | What it costs |
| --- | --- | --- |
| Share link on the lesson page and in the table of contents, chosen | One click, own copy, no sign-in, works in the existing lesson page | Links live on Concord's servers; a link cannot be pulled back once students have copied it |
| Sage Modeling Drive folder shared view-only with the class | Files sit in her Red Clay Drive, where she can see them | Opening a Drive file opens that one file, not a copy; students must save to their own Drive first, and the forum reply warns two people editing one file can overwrite or corrupt it |
| .sagemod file attached in Schoology | Inside Schoology, where students already go | Students download it, then File, Open, Local File; slower, and outside the lesson page |

### Privacy

A share link holds whatever is in the model, and anyone who has the link can
open it. Starter models hold no student information. Student directions ask for no full names, faces or personal details in the model or the screen capture, so the only record of who
made it is the lesson page box, which sits in her Red Clay script.
[Assumption: Concord's share links are unlisted, meaning not searchable; not
seen stated by Concord.] Fictional test students only during building, per the
lesson-site skill.

### Assumptions to test before building

- A starter share link opens as an editable copy for a student who is not signed in.
- The district lets SageModeler save to student Red Clay Google Drives; if not, Local File and the share link still work.
- Images found through Image Search stay in a saved and shared model.
- A screen capture of a model and its graph stays readable after the lesson page shrinks the photo before saving.

## Next steps

The build goes one cycle ahead of the class, starting with Cycle 10, which
begins December 14. Each step waits for her yes.

1. Build the Cycle 10 starter model and run the two-account test: a starter link opened by a test student account, saved to Drive and to a local file, then shared back, and a screen capture added to a test lesson page's photo box to check it is still readable after the page shrinks it.
2. Create the Red Clay Sage Modeling folder, owner only, and store the Cycle 10 master there.
3. Add the Sage modeling column to the class site's table of contents, in the next script release she approves.
4. Add the model page to Cycle 10's lesson page, built to the Cycle 09 rules, including rule 4.16: no page gives a link's direction.
5. Add the progression to this skill (SKILL.md section 4) so later cycles are built the same way.
