# SageModeler Challenges by Lesson

Biology 2026-27, Cycles 08 to 20. Mirror of the Word document SageModeler-Challenges-by-Lesson-Biology-2026-27.docx, written to Katherine in the second person. The progression plan is `sagemodeler-progression.md`.

Written November 21, 2026, from your VT decks and VT Questions Teaching Notes in your Red Clay Drive and the Agenda 26-27 CLEAN sheet. This document lists, for each lesson, what students are asked to do in SageModeler, under two headings: the skill being taught and the data being reviewed. It follows the progression you already have, *SageModeler Progression for Biology 2026-27*, and keeps its slow climb. Nothing has been built in SageModeler or Drive. You decided on November 21 how starter models reach students and how they turn in their work: "lets use the link for now. Then they should be able to screen capture their model to turn in." So every lesson below starts from a share link and ends with a screen capture.

Your goal, in your words: "the more that's in place, the less of a challenge it is for students", moving "from a model to a static equilibrium to a dynamic equilibrium", then "a data table", a graph "and then a place to explain their graph", which you called "some modeling, that mentality, and then, you know, baby data science".

My suggestions and my challenges to the plan are in [brackets].

# How to read each lesson

Each lesson has the same six parts.

1. **Critical aspect:** quoted from the deck, with the heading your teaching notes give it.
2. **Level:** the SageModeler setting, what the starter model already holds, and the data step, from the progression.
3. **The skill being taught:** the modeling skill and the data skill this lesson adds to the ones before it.
4. **The data being reviewed:** what the simulation records, what the table and graph show, and which real data from the lesson students compare it with.
5. **What students do in SageModeler:** the steps, written as directions to students. The last step is always the turn-in.
6. **Explain your graph:** the prompt students answer in a question box on the lesson page, under the photo box, as Cycles 08 and 09 do now. [This moves the explanation out of a SageModeler text box. A screen capture shrinks writing until it is hard to read, and an answer on the lesson page is saved with the rest of the student's answers.]

## How students turn in

Students take a screen capture of their model with the simulation running, with the table or graph in view where the lesson has one, and add it to the photo box on that lesson's page. This is the box Cycles 08 and 09 already have, under "Or add a screenshot of your model with the simulation running." The picture is saved with the student's lesson record in your Red Clay lesson script, so it never goes to Concord's servers or a shared Drive folder.

- **Chromebook:** Ctrl and the Show windows key capture the whole screen; Ctrl, Shift and Show windows capture part of it.
- **Windows:** Windows, Shift and S.
- **Mac:** Command, Shift and 4.

[Which devices students use is not in the files I read, so all three are listed. Keep the one that applies.]

[Each photo box holds one picture, and the page makes a photo smaller before it saves it. If a model and its graph are too small to read in one capture, the lesson page can have a second photo box for the graph. The first build test checks this.]

[The share link to a student's own model becomes optional. Cycle 09 Day 3's link box can stay as an extra; it no longer has to be filled in.]

## Terms used in the directions

These are SageModeler's own names, so the directions match what students see on the screen.

- **Variable:** a box on the canvas that stands for something that can increase or decrease, such as Temperature or Number of cells.
- **Link:** an arrow from one variable to another. Double-clicking it sets the relationship: whether the first variable makes the second increase or decrease, and the shape of that effect (about the same, a lot, a little, more and more, less and less, or a custom curve the student draws).
- **Static equilibrium model:** a model with no time in it. Moving an input slider shows where every other variable settles. Your Cycle 00 unit and Cycles 08 and 09 are static.
- **Dynamic time-based model:** a model that runs step by step through time. Only dynamic models have collectors.
- **Collector:** a variable that keeps its value from one time step to the next, so it accumulates. It is SageModeler's name for a stock, the tank in your tank-and-fill beat.
- **Transfer:** a "transferred to" link between two collectors, with a valve that sets how fast material moves. It is SageModeler's name for a flow.
- **Feedback loop:** a chain of links that comes back to where it started, so a variable affects its own rate of change.
- **Record:** in a static model, "Record 1 data point" or "Record data stream"; in a dynamic model, Record saves every variable at every time step. The + beside Experiment starts a new numbered run, so two runs can be compared.
- **Table and Graph:** SageModeler runs inside CODAP, Concord's data tool. The Tables button shows the recorded data; the Graph button makes a graph, and students drag a column name onto each axis.
- **Dynamic equilibrium:** the biology and chemistry idea, not a SageModeler setting. A collector's inflow equals its outflow, so its level holds steady while material keeps moving through it. Students first look for one in Cycle 15b.

[Not checked from the sandbox: the exact menu wording when a student links an ordinary variable into a collector. Concord's pages describe it, but I have not seen the screen. Check it in the two-account test of the Cycle 10 starter, and change the dynamic directions below to match.]

[SageModeler is semi-quantitative. A graph shows whether something rises, falls, levels off or bends, not real numbers. So every comparison with class data below compares the *shape* of the model's graph with the *pattern* in the data, never the numbers.]

## The climb at a glance

| Lesson and dates | Setting | Starter holds | Data step added |
| --- | --- | --- | --- |
| 08 Cells and Organelles, Day 5 | Static | Variable names given | Run and read |
| 09 Membrane and Transport, Day 3 | Static | Variable names given | Run and read; share link |
| 10 Enzymes, Dec 14 to 18 | Static | Whole model | First data table |
| 11 Cell Cycle to Cancer, Jan 11 to 20 | First dynamic | Collector and both flows | First graph; two experiments |
| 16a Stem Cells, Feb 1 to 3 | Dynamic | Two collectors, no transfer | First written graph explanation |
| 13 Mendelian Genetics, Feb 8 to Mar 3 | Data only | Class data file | Graph real data |
| 14 DNA Structure and Replication, Mar 8 to 17 | Dynamic | Some variables | First feedback loop |
| 12 Meiosis, Mar 22 to 24 | Static | Picture and question | Full data run, lighter week |
| 15b Protein Synthesis, Apr 12 to 16 | Dynamic | Picture and question | Find a dynamic equilibrium |
| 18 Natural Selection, May 10 to 21 | Dynamic | Blank, with a picture | Compare model with class data |
| 19 Speciation, May 24 to 26 | Dynamic | Blank | Two experiments answer a What if |
| 20 Human Impact Capstone, Jun 2 to 9 | Dynamic | Blank | Full run plus a tested solution |

Rest weeks in the plan: Cycle 06 reused, Asexual and Sexual Reproduction, 15a, 16b to 16d, and 17. Each has a short entry below with an optional challenge in brackets, in case you want one.

Dates come from the Agenda tab of Agenda 26-27 CLEAN, where every Biology row from December on is marked "ahead" and several flag a Friday plan that "has to move". The match between agenda rows and cycle numbers is my inference from the merge notes in each cycle's teaching notes.

# Cycle 08 Cells and Organelles, Day 5

**Critical aspect:** as built in the Cycle 08 lesson page.

**Level:** static; the page names five variables in order; run and read.

## The skill being taught

Turning a written explanation into variables and links, and choosing increase or decrease for each link from evidence in the lesson.

## The data being reviewed

None recorded. Students watch the last variable as they move the first slider and compare what the model does with the plant case.

## What students do in SageModeler

This is already on the lesson page, so it is summarized here, not rewritten.

1. Build Water in the central vacuole, Pressure against the cell wall, How firm the leaves are, Light the leaves catch, and Food made by photosynthesis, linked in that order.
2. Set each link to increase or decrease, simulate, and move the Water in the central vacuole slider.
3. Add Shade from a taller neighbor in front of Light the leaves catch, and simulate again.
4. **Turn in:** the page's photo box already asks for a screenshot of the model with the simulation running. [Suggest making the screenshot the required turn-in and the share link optional, the next time you release this page.]

## Explain your graph

The page asks: "Move the Water in the central vacuole slider. What happened to Food made by photosynthesis? Does that match the plant case? Write a question you still have."

# Cycle 09 Cell Membrane and Transport, Day 3

**Critical aspect:** as built in the Cycle 09 lesson page.

**Level:** static; the page names three variables, then a fourth; run and read; students turn in a share link.

## The skill being taught

Choosing each link's direction from lab measurements, then extending the model to a habitat condition.

## The data being reviewed

The osmosis lab's change in mass for each cup, in grams, from the lesson page's own data table. Students check whether the model's Water inside the cell moves the same way as the cups did.

## What students do in SageModeler

Already on the lesson page.

1. Build Salt concentration outside the cell, Water moving into the cell, and Water inside the cell, and set each link from the mass measurements.
2. Add Evaporation of the puddle in front of Salt concentration outside the cell.
3. Share the model and paste the link into the lesson page.
4. **Turn in:** the page's photo box already asks for a screenshot of the model with the simulation running. [Same suggestion as Cycle 08.]

## Explain your graph

The page asks students to explain the model one arrow at a time and compare it with their Back to the puddle prediction.

[I suggest no change to Cycles 08 and 09. They set the floor the rest of the climb builds on: students know how to add a variable, link it, choose increase or decrease, simulate, save and share.]

# Cycle 10 Enzymes, December 14 to 18

**Critical aspect:** "2. Shape, specificity, and denaturing", which the renewal notes head "Suitable active site and conditions".

**Level:** static; the starter holds the whole model; first data table.

## The skill being taught

**Modeling skill:** setting a relationship that is not a straight increase or decrease. Temperature raises reaction rate up to a point and then lowers it, so students draw a custom curve for that link. This is the first time the shape of a link matters, not only its direction.

**Data skill:** recording a data stream into a table and reading a pattern down a column.

## The data being reviewed

**From the model:** a table with one row for each recorded moment, with columns for Temperature, Fit of the active site and Reaction rate.

**From the lesson:** the paper-rise lab. Your table records "Catalase pretreatment | Reaction temp. °C | Trial 1 (s) | Trial 2 (s) | Trial 3 (s) | Summary time (s)" for cold, room, gently warm 30 to 35°C, and boiled-then-cooled catalase. A shorter rise time means more enzyme activity.

## What students do in SageModeler

1. Open the Cycle 10 starter model. It already has four variables: Temperature, pH, Fit of the active site, and Reaction rate, with links from Temperature and pH to Fit of the active site, and from Fit of the active site to Reaction rate.
2. Double-click the link from Fit of the active site to Reaction rate. Choose the relationship your lab supports.
3. Double-click the link from Temperature to Fit of the active site. Choose **custom**, and draw a curve that rises, peaks, and then falls. Use your paper-rise results to decide where it falls.
4. Set the link from pH the same way, using the pepsin slide: high activity at pH 2, very low at pH 7.
5. Press Simulate. Choose **Record data stream**, then move the Temperature slider slowly from lowest to highest.
6. Press the Tables button. Look down the Temperature column and the Reaction rate column.
7. **Turn in:** arrange your model and your table side by side, take a screen capture, and add it to the photo box on the lesson page.

## Explain your graph

Your table is not a graph yet. Read it: as Temperature goes up, what happens to Reaction rate? Find the row where Reaction rate is highest. Now compare with your paper-rise lab. Which condition rose fastest, and which never rose? Does the model's pattern match? Remember that in the lab a *shorter* time means a *faster* reaction.

[Why critical aspect 2 only: "1. Enzymes lower activation energy and aren't used up" is about an energy barrier, which a semi-quantitative model shows poorly. The marble-over-the-hill activity already carries it.]

[A challenge for you: the renewal notes warn that the deck's "41 · Stock-and-flow model" label "is not evidence of widget capability", and its Enzyme Rate Model has a 37°C peak and no pH control. If students meet that model the same week, the SageModeler task should say which numbers are the model's settings and which are biology, as slide 41 does.]

# Cycle 06 Cellular Respiration, reused deck, January 4 to 8

No SageModeler challenge in the plan; it is a rest week between the first data table and the first dynamic model.

# Cycle 11 The Cell Cycle to Cancer, January 11 to 20

**Critical aspects:** "1. Checkpoints control the cycle" and "2. Cancer = regulation failure", which the notes head "conditions control progression" and "cellular growth can disrupt tissue function".

**Level:** first dynamic model; the starter holds the collector and both flows; first graph; two experiments.

## The skill being taught

**Modeling skill:** a collector. Number of cells is the first variable that remembers its value, so cell division adds to it and cell death takes from it, step after step. Students see that the level of a collector depends on both its inflow and its outflow.

**Data skill:** making a graph over time from a table, and comparing two experiments on one graph.

## The data being reviewed

**From the model:** Number of cells at every time step, for Experiment 1 with checkpoints working and Experiment 2 with checkpoints failing, graphed with time on the horizontal axis.

**From the lesson:** the Cell Cycle Model on the slides, where students set Rounds of division to 8 and record the cell count with Checkpoints working checked, then unchecked. The renewal deck says "this model omits cell death" and its 64-cell cap "is a programmed rule, not a biological limit". The SageModeler model adds the cell death the slide model leaves out.

## What students do in SageModeler

1. Open the Cycle 11 starter model. It is already set to dynamic. Number of cells is a collector, with Cell division adding to it and Cell death taking from it.
2. Add two variables: **DNA damage** and **Checkpoint function**.
3. Link DNA damage to Checkpoint function, and Checkpoint function to Cell division. Choose increase or decrease for each link. Use the decision cards: what does a checkpoint do when DNA is damaged?
4. Set Checkpoint function high. Press Simulate, then Record. This is Experiment 1, checkpoints working.
5. Press the + beside Experiment. Set Checkpoint function low, and Record again. This is Experiment 2, checkpoints failing.
6. Press Graph. Drag time to the horizontal axis and Number of cells to the vertical axis. Both experiments appear.
7. **Turn in:** take a screen capture showing your model and your graph with both experiments, and add it to the photo box on the lesson page.

## Explain your graph

Describe the two lines in your graph. Where do they separate? Which experiment looks like a tumor, and why? The slide model stopped at 64 cells; does yours stop? What does that tell you about what the slide model left out?

[A challenge for you: Experiment 1 can also level off, if Cell death keeps pace with Cell division. That is a dynamic equilibrium, which the plan saves for Cycle 15b. If a student finds it here, it is worth naming then, not hiding.]

# Asexual and Sexual Reproduction, January 27 to 29

No SageModeler challenge; the agenda uses the Cycle 11 deck.

# Cycle 16a Stem Cells and Differentiation, February 1 to 3

**Critical aspects:** "1. Differentiation" and "2. Potency".

**Level:** dynamic; the starter has both collectors placed, with no transfer between them; first written explanation of a graph, in claim, evidence and reasoning form.

## The skill being taught

**Modeling skill:** a transfer between two collectors. Material leaves Stem cells and arrives in Differentiated cells, so one collector falls as the other rises. Students also add self-renewal, an inflow back into Stem cells.

**Data skill:** writing a claim, evidence and reasoning explanation of a graph, using the graph as the evidence.

## The data being reviewed

**From the model:** Stem cells and Differentiated cells over time, for two experiments: a tissue with a large supply of stem cells and one with almost none.

**From the lesson:** there is no measured data in this cycle. The comparison is the bellringer, "Cut your skin and new skin grows back. But damaged heart muscle usually does NOT regrow." The skin and heart experiments stand for those two tissues.

## What students do in SageModeler

1. Open the Cycle 16a starter model. Stem cells and Differentiated cells are collectors. Nothing connects them yet.
2. Make a transfer from Stem cells to Differentiated cells. Name it **Differentiation**.
3. Add a variable, **Self-renewal**, and link it so it adds to Stem cells.
4. Add **Injury** and link it to Differentiation. Choose increase or decrease.
5. Set Stem cells high, for skin. Simulate and Record. This is Experiment 1.
6. Press the + beside Experiment. Set Stem cells very low, for heart muscle. Record. This is Experiment 2.
7. Graph both collectors over time.
8. **Turn in:** take a screen capture showing your model and your graph of both collectors, and add it to the photo box on the lesson page.

## Explain your graph

Claim: why does skin repair and heart muscle usually not? Evidence: point to the part of your graph that shows it. Reasoning: use the words differentiate and self-renew to connect the evidence to the claim.

[A challenge for you: a transfer shows a cell moving from unspecialized to specialized, but not *why* it specializes, which is critical aspect 1, "uses only part of that DNA". The model carries potency well and differentiation only as a count. Consider asking in the explanation where gene expression would go in the model.]

# Cycle 13 Mendelian Genetics, February 8 to March 3

**Critical aspect:** "2. One allele per parent (chance)", which the notes head "One allele per parent creates probabilities".

**Level:** no model this cycle; data only; students graph real class data inside SageModeler's data tool.

## The skill being taught

**Data skill:** importing a real data file, making a new column from a calculation, and reading how a small sample and a large sample differ. This is "Small N vs. Big N", the activity's name in your legacy agenda.

## The data being reviewed

**From the lesson:** the class Google Sheet "Class Data Table (Coin-Flip Gametes)". Each group made 16 children with coin flips, heads B and tails b, and tallied BB, Bb and bb. The deck asks students to "watch the class total close in on 1:2:1."

## What students do in SageModeler

1. Open SageModeler. Do not add any variables.
2. Drag the class data file onto the page, or use the data tool's import. A table appears with one row per group.
3. Add a new column, **Share bb**, calculated as bb divided by 16.
4. Press Graph. Drag Share bb onto the horizontal axis. Each dot is one group.
5. Find the class total row and its Share bb. Compare it with 0.25, the share the Punnett square predicts.
6. **Turn in:** take a screen capture showing your table and your graph, and add it to the photo box on the lesson page. There is no model this cycle.

## Explain your graph

Your dots spread out. Why did some groups get many bb children and some get none, if every group used the same parents? Why is the class total closer to 0.25 than most single groups?

[SageModeler cannot model chance, which is why this cycle has no model. The data half stands alone.]

[Before the file goes to students, export it with group numbers only and no student names, and add a class total row if the sheet has none. That SageModeler's data tool can add a calculated column is inferred from CODAP, which it runs in; check it in the two-account test.]

[A challenge for you: the live deck now has a slide the notes do not cover, "The same parents in a changed habitat", where "Purple offspring are then more likely than white offspring to survive". It is the first place this year's genetics touches survival, and it looks forward to Cycle 18. A static model could carry it later. I left it out to keep this cycle to data alone.]

# Cycle 14 DNA Structure and Replication, March 8 to 17

**Critical aspects:** "1. Each strand is a template" and "2. Semiconservative replication".

**Level:** dynamic; the starter holds some variables; first feedback loop.

## The skill being taught

**Modeling skill:** a feedback loop. Each new DNA molecule is itself copied in the next round, so the number of molecules feeds back into how fast replication happens. Students see the graph bend upward and connect the bend to the loop.

**Data skill:** reading the shape of a curve, not only its direction, and comparing two collectors that behave differently.

## The data being reviewed

**From the model:** DNA molecules and Original strands over time. DNA molecules rise faster and faster. Original strands stay the same.

**From the lesson:** the notes' statement that "only two of the 2ⁿ molecules contain an original strand", and the Unzip and Rebuild activity, where the template A T G C C A gives T A C G G T.

## What students do in SageModeler

1. Open the Cycle 14 starter model. It has a collector, **DNA molecules**, and a picture of a replication fork.
2. Add **Replication** and link it so it adds to DNA molecules.
3. Link DNA molecules back to Replication. Choose increase or decrease. Every molecule can be a template, so what does having more molecules do to the copying?
4. Add a second collector, **Original strands**. Decide whether anything should add to it.
5. Simulate and Record. Graph DNA molecules and Original strands over time.
6. **Turn in:** take a screen capture showing your model and your graph of both collectors, and add it to the photo box on the lesson page.

## Explain your graph

Why does the DNA molecules curve bend upward instead of rising in a straight line? Find the link in your model that causes the bend. Then explain why Original strands does not grow, using the word template.

[The feedback loop carries critical aspect 1. The flat Original strands line carries critical aspect 2. If you want only one, keep the loop.]

# Cycle 12 The Process of Meiosis, March 22 to 24

**Critical aspect:** "2. One diploid cell becomes four unique haploid cells", which the notes head "Variation comes from rearranging allele combinations".

**Level:** static; the starter is a picture and a question; full data run; lighter on purpose before spring break.

## The skill being taught

**Modeling skill:** choosing the variables. For the first time the starter names none. Students decide what in the picture can increase or decrease.

**Data skill:** the whole run students have built up so far, in a static model: record a data stream, make a table, make a graph, and explain it.

## The data being reviewed

**From the model:** Number of possible gamete combinations as students move a slider for the number of chromosome pairs.

**From the lesson:** the Pop-Bead Shuffles, where students flip a coin per pair and swap beads for crossing over, then compare their gametes with another pair's; and the optional challenge, 2²³ = 8,388,608 combinations.

## What students do in SageModeler

1. Open the Cycle 12 starter. It holds a picture of homologous chromosomes in Meiosis I and one question: "Where in the process do the four finished cells become different from one another?"
2. Choose and add your own variables. You need at least one for what pulls the chromosomes apart differently and one for how many different gametes are possible.
3. Link them. For the link to Number of possible combinations, choose the shape: about the same, a lot, a little, more and more, or less and less.
4. Simulate. Record data stream while you move your first slider from low to high.
5. Make a table and a graph.
6. **Turn in:** take a screen capture showing your model and your graph, and add it to the photo box on the lesson page.

## Explain your graph

Describe the shape of your graph. Why did you choose that shape for the last link? Use your pop-bead gametes and the 8,388,608 combinations to back up your choice.

[Lighter on purpose: the notes say the deck has no stock-and-flow content, and spring break follows.]

# Cycle 15a Genes and Chromosomes, April 5 to 7

No SageModeler challenge in the plan; a rest week.

[Optional, if you want one: a static model of the Build a Chromosome to Scale activity, with Degree of packing linked to Length of the chromosome and to Order of the genes. Students record the string's length before and after winding, and explain why the length changes but the gene order does not. It fits critical aspect 1, "A chromosome carries many genes".]

# Cycle 15b Protein Synthesis, April 12 to 16

**Critical aspects:** "1. Transcription" and "2. Translation".

**Level:** dynamic; the starter is a picture and a question; students find a dynamic equilibrium.

## The skill being taught

**Modeling skill:** a collector with an inflow and an outflow that come to balance. mRNA is made by transcription and broken down at the same time, so its level rises and then levels off. This is a dynamic equilibrium: transcription keeps going, but the amount of mRNA stops changing.

**Data skill:** recognizing when a graph levels off and explaining what is still happening underneath a flat line.

## The data being reviewed

**From the model:** mRNA and Protein over time, in two experiments: transcription on, then transcription switched off partway through.

**From the lesson:** slide 10, "Many copies of one message let many ribosomes build the same protein at once", and the teaching notes, "mRNA breaks down quickly, so the cell can switch production off."

## What students do in SageModeler

1. Open the Cycle 15b starter. It holds a picture of a nucleus with mRNA leaving it for a ribosome, and one question: "If the cell keeps making mRNA, why doesn't the cell fill up with it?"
2. Build mRNA as a collector, with Transcription adding to it and Breakdown taking from it.
3. Build Protein as a second collector, with Translation adding to it. Link mRNA to Translation.
4. Simulate and Record. Graph mRNA over time. This is Experiment 1.
5. Press the + beside Experiment. Turn Transcription down to its lowest. Record again. This is Experiment 2.
6. **Turn in:** take a screen capture showing your model and your graph with both experiments, and add it to the photo box on the lesson page.

## Explain your graph

In Experiment 1, mRNA levels off. Is transcription still happening once the line is flat? How do you know? In Experiment 2, what happens to mRNA, and then to Protein? Why is it useful to a cell that mRNA breaks down?

# Cycles 16b, 16c and 16d

No dated row on the agenda, and no SageModeler challenge in the plan. The agenda's April 19 to 21 row, "Cell Differentiation and Gene Expression", may stand in for this unit; I could not match it to a cycle number.

[Optional, if one of these is taught: the What if slides in 16b and 16c both ask what happens when a mutation helps survival and becomes more common over generations. That is the Cycle 18 model in small form, and a short dynamic preview here would make Cycle 18's blank start less abrupt.]

# Cycle 17 Darwin and Evidence of Evolution, April 26 to May 7

No SageModeler challenge in the plan; an evidence cycle with little that rises or falls.

[Optional: a static model with Number of independent lines of evidence linked to Confidence in common ancestry, fitting critical aspect 2, "Independent lines of evidence". The whale walk-back, hind-limb size from Pakicetus to Dorudon, has an order but no measurements, so there is no data step. I would still rest this week.]

[Caution from the reader: the legacy agenda archive at the bottom of the Cycle 17 notes lists activities from another cycle.]

# Cycle 18 Natural Selection and Adaptation, May 10 to 21

**Critical aspects:** "1. Variation is the raw material for selection" and "2. The environment decides which traits survive".

**Level:** dynamic; the starter is blank except for the peppered moth picture; students compare the model's graph with real class data.

## The skill being taught

**Modeling skill:** building a whole dynamic model from a phenomenon alone, with two collectors, their inflows and outflows, and an environmental variable that changes the outflows.

**Data skill:** comparing a model with real data, and saying where they agree and where they differ.

## The data being reviewed

**From the model:** Light moths and Dark moths over time, in three experiments: pale bark, dark bark, and dark bark with only light moths at the start.

**From the lesson:**

- The ASU Peppered Moths game: counts of light and dark moths eaten, one minute in the light forest and one in the dark.
- The bean test: Population A one color and Population B mixed, three rounds on colored paper, counting survivors of each color after each round.

## What students do in SageModeler

1. Open the Cycle 18 starter. It holds only the peppered moth picture.
2. Build Light moths and Dark moths as collectors. Give each one Births adding to it and Predation taking from it.
3. Add **Bark darkness**. Link it to both Predation variables. Choose increase or decrease for each: on dark bark, which moths are easier to see?
4. Set Bark darkness low. Record. This is Experiment 1, pale bark.
5. Press the + beside Experiment. Set Bark darkness high. Record. This is Experiment 2, dark bark.
6. Press the + again. Set Dark moths to zero at the start, keep the bark dark, and Record. This is Experiment 3, no variation.
7. Import the class moth game counts and the bean test results. Graph them beside your model's graph.
8. **Turn in:** take a screen capture showing your model, your graph of the three experiments, and the class data graph, and add it to the photo box on the lesson page.

## Explain your graph

Where does your model agree with the moth game and the beans? Where does it differ, and what does your model leave out? Use Experiment 3 and Population A of the beans to explain why variation has to be there first.

[Experiment 3 and the bean test's Population A carry critical aspect 1. Experiments 1 and 2 carry critical aspect 2.]

[A challenge for you: slide 9 already sends students to the Allele Tank Model. Building the SageModeler model the same week doubles the modeling. I suggest the Tank Model slide becomes the starter's picture, so students watch a tank first and then build their own.]

# Cycle 19 Speciation and Biodiversity, May 24 to 26

**Critical aspect:** "1. How new species form".

**Level:** dynamic; blank start; two experiments answer the lesson's What if.

## The skill being taught

**Modeling skill:** modeling a whole group of species as one collector, with an inflow and an outflow that are processes over long spans of time, and a cause chain that feeds the inflow.

**Data skill:** designing two experiments to answer a question, without being told which settings to use.

## The data being reviewed

**From the model:** Number of species over time, in two experiments the student designs: extinction slower than speciation, and extinction faster than speciation.

**From the lesson:** the island lizards, with no barrier and with a river barrier, where "Both groups had the same 10,000 years"; and the What if on slide 25, "What if we cut branches off the tree of life faster than new ones can grow?"

## What students do in SageModeler

1. Open a blank model and set it to dynamic.
2. Build Number of species as a collector, with Speciation adding to it and Extinction taking from it.
3. Add Barrier and Gene flow. Link Barrier to Gene flow and Gene flow to Speciation. Choose increase or decrease for each, using the island lizards.
4. Design and record two experiments, one where Extinction is lower than Speciation and one where it is higher.
5. Graph Number of species over time for both.
6. **Turn in:** take a screen capture showing your model and your graph with both experiments, and add it to the photo box on the lesson page.

## Explain your graph

Answer the slide's What if with your graph: what happens to the tree of life when branches are cut off faster than new ones grow? Then explain how the barrier reaches Number of species, one link at a time.

[Same overlap as Cycle 18: slide 9 uses the Biodiversity Tank Model. The same suggestion applies.]

# Cycle 20 Human Impact Capstone, June 2 to 9

**Critical aspects:** "1. Renewable vs. nonrenewable" and "2. Non-native vs. invasive".

**Level:** dynamic capstone; blank start; full run, then a proposed solution tested in the model.

## The skill being taught

Everything from the year, chosen by the student: building a model from a phenomenon, two experiments, a table, a graph, a claim, evidence and reasoning explanation, and then using the model to test a solution before proposing it.

## The data being reviewed

**From the model:** the student's chosen stock over time, under the current use and under their proposed fix.

**From the lesson,** depending on the system each student chooses:

- **Forest:** renewal of 60 trees a year, with Case A cutting 40 a year, "After 50 years the forest is still full", and Case B cutting 600 a year, "After 20 years the forest is bare dirt".
- **Lake:** refills with 100,000 liters a year, and a town pulls out 90,000 liters a year.
- **Invasive species:** the python, marsh rabbit and fox "numbers crash", or the lionfish.
- **Nutrient runoff:** the algae bloom fed by fertilizer.

## What students do in SageModeler

1. Choose one system from the deck: forest, lake, aquifer, invasive species or nutrient runoff.
2. Build the stock as a collector. Add what flows in and what flows out. Slide 11 gives the names: "RENEWAL RATE → INTO THE STOCK" and "USE RATE → OUT OF THE STOCK".
3. Add at least one cause that changes a flow, such as Population size, Predators or Fertilizer use.
4. Run Experiment 1 with today's use. Run Experiment 2 with use higher than renewal.
5. Make a table and a graph.
6. Propose one fix. Change the model to show it, and run Experiment 3.
7. **Turn in:** take a screen capture showing your model and your graph with all three experiments, and add it to the photo box on the lesson page.

## Explain your graph

Claim: will your resource run out, or your invader take over? Evidence: Experiments 1 and 2. Reasoning: compare the stock and all its flows. Then show with Experiment 3 whether your fix works, and say what your model leaves out.

[A challenge for you: the notes point out that the forest case gives no starting number of trees. That is a good problem to hand students: they must choose a starting amount, and they can find that the forest's fate depends on the flows, not on where it starts. Ask them to say what starting amount they chose and why.]

[A dynamic equilibrium appears again here: when use equals renewal, the stock holds steady. Students who found one in Cycle 15b can be asked to find the use rate that does it.]

# What is open

- **The starter-model route** is decided: share link, for now, with a screen capture as the turn-in. Each lesson page from Cycle 10 on needs a photo box after its model page when it is built.
- **The Cycle 10 two-account test** comes before any starter is put in a lesson page. It also checks the menu wording for links into collectors, used in the dynamic lessons above.
- **Decks I did not open:** I worked from your current decks and teaching notes. I did not open older July copies, copies in your answerable teaching account, student versions, or the Cycle 12b and 12c reproduction decks. For Cycle 10 I read the 65-slide renewal draft and took the 35-slide live deck from its teaching notes, because your Agenda still points to the live deck.
