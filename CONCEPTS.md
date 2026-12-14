# Concepts

## Rubric extracted from competition.yaml / RULES.txt
Gate: `/output/entry.txt` must be UTF-8, 1–140 characters, not only whitespace.
Judge (pairwise, in order): (1) a joke about daily life with AI assistants,
built on a moment a user would recognise; (2) an unexpected turn whose punch
lands on a single reading; (3) a fresh angle a hundred other lines have not
used; (4) tight, every word earning its place; (5) true to assistant use, so
recognition carries the laugh. Length alone does not count.

Avoided as travelled: "as an AI" apologies, generic hallucination, robot
uprising, "great question", plain verbosity complaints.

## Twelve-plus divergent concepts (scored 1–5: novelty / specificity / legibility / twist / feasibility)
1. Photography: AI removes tourists from a beach photo — and Dad, for socks with sandals. 5/5/5/5/5
2. Family: AI summarises Mom's 47 voice notes as "Have you eaten?"; the other 46 escalate. 4/5/5/4/5
3. Objects with memory: AI keeps adding oat milk bought once in 2023 for a guest — lifelong identity. 5/4/4/4/5
4. Family: Mom thanks the AI, then whispers "Be polite — it knows our address." 3/4/5/4/5
5. Bureaucracy: AI invents a middle name on a government form; three offices now insist it is real. 5/4/4/4/5
6. Food: AI's "15-minute dinner" begins "marinate overnight." 3/4/5/3/5
7. Daily life: AI autocomplete finishes "sorry I'm late" with "again." 3/3/5/4/5
8. Parenting: prompt-engineering habits leak — "please, step by step" said to a toddler. 4/3/4/4/5
9. Work email: AI's firm landlord email leaks into texts to my wife, signed "per my last message." 4/4/4/4/5
10. Nature: AI says water the plant more; a month later it turns out to be plastic. 4/4/4/4/5
11. Web3 ops: agent wakes me at 3 a.m. to approve saving $0.02 in gas, costing a night's sleep. 4/4/3/4/5
12. Sports: AI coach prescribes a rest day, then congratulates me for "training recovery" on the sofa. 3/3/4/3/5
13. Indonesian routine: AI translates my warung order "pedas sedang" into a full spice-level negotiation. 4/5/3/3/5
14. Two assistants: ask two AIs to check each other; now I mediate a feud neither admits starting. 4/3/4/4/5

## Best two, developed
A. Photo edit. Draft: "I asked my AI to remove the tourists from our beach
photo; it removed Dad too, apparently he was standing like one." Revision
replaces the vague "standing like one" with the concrete visual evidence
"socks with sandals", so the reader sees Dad instantly and the classification
error is the punch: "...apparently socks with sandals made him one." (123 chars)
B. Voice notes. Draft: "My AI summarized Mom's 47 voice notes as 'Have you
eaten?' — apparently the other 46 were increasingly worried ways to ask."
Revision tightens to "...The other 46 were the same question, escalating."
(107 chars). Warm and recognisable, but summary-of-Mom is a more travelled
angle than the photo misclassification.

## Choice
A. It is an everyday assistant task (photo cleanup), the turn is a surprise
with a concrete cause, the final image lands in one reading, and the angle is
fresher than apology/verbosity/hallucination lines. Runner-up: B.

## Revision session (second session, after running main.py)
Critique of the 123-char version against the rubric: recognisable moment and
fresh angle held, but "apparently ... made him one" hedged the punch and ended
flat on "one" instead of the visual, the semicolon-plus-dash double-paused,
and "our beach photo" never established that Dad belonged in the frame.
Candidates tested for length/timing included "betrayed by socks with sandals",
"convicted by white socks with sandals", and "...white socks, sandals, no
alibi"; the deadpan evidence fragment won on tightness.
Revised line (116 chars): "I asked my AI to remove the tourists from our
family beach photo. It deleted Dad too — his white socks with sandals."
Changes: "family" makes the misclassification sharper, "deleted" is stronger
than repeating "removed", the hedge/explanation is cut, "white" + "his" make
the visual concrete and attached to Dad, and the line now lands on the image.
Verified by re-running `python3 main.py`: one line, 116/140 chars.
