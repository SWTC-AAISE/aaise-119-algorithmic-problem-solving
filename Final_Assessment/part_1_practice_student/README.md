# Ungraded Part 1 Practice - Student Task Guide

Practice completing and checking algorithms inside an application whose data and
output are already supplied. Work individually; use course demos, references and
AI help as needed. Predict small expected results before checking the code.

This practice has **no grade, required submission, deadline or written reflection**.
The understanding checks below are for discussion or self-checking; you do not
need to write answers or create another README.

## Set Up Your Working Folder

Copy this entire folder, including sample_output, to a local practice location.
Open that folder in VS Code and select your course Python interpreter. Keep all
the Python files together; open the integrated terminal in this same folder.

| File | Your role |
| --- | --- |
| task_a_checkouts.py | Complete repeated_loans_set; keep the supplied scan and main. |
| task_b_center_routes.py | Complete find_center_route; keep reconstruction, validation calls and main. |
| task_c_reading_rank.py | Repair rank_readings; keep the sorting key, input checks and main. |
| test_practice.py | Complete the English test checklists; select the task to check. |
| practice_data.py | Inspect CHECKOUTS, CENTER, READINGS, PROFILE and WEIGHTS; leave the fixtures unchanged. |
| practice_support.py, show_results.py, console_style.py | Supplied validation, presentation and colors; no implementation work required. |
| sample_output/ | Correct completed-output references, supplied as text and images. |

A and B contain unfinished functions that deliberately raise NotImplementedError.
C runs but has two logic defects. The tests also contain unfinished placeholders.
These are the places you will complete; an initial error does not mean you need
to rebuild the application or its supporting modules.

## Work and Test One Task at a Time

Start with A. Complete its function, run its application, then add its assertions.
Replace each relevant NotImplementedError with your implementation or actual tests.
Keep the other tasks unfinished until you reach them.

At the top of test_practice.py, set TEST_TASK to "A", "B" or "C". This runs only
that task's checks. Use "ALL" after completing all three tasks and their tests.
The supplied empty-input example is complete, but it still needs your Task A
function to work before it can pass.

| Task | Application command | Test selection |
| --- | --- | --- |
| A | py -3.14 task_a_checkouts.py | TEST_TASK = "A" |
| B | py -3.14 task_b_center_routes.py | TEST_TASK = "B" |
| C | py -3.14 task_c_reading_rank.py | TEST_TASK = "C" |

After setting the test selection, run:

```powershell
py -3.14 test_practice.py
```

Use your course interpreter if its command differs. Run tests without -O.
Write expected values from the stated rules rather than copying the program's
actual results into an assertion. A failing assertion can correctly reveal a bug.

## Task A - Which Checkouts Need Review?

**The problem:** An equipment desk's checkout log contains repeated entries.
Staff need each repeated loan ID listed once so they can investigate it.

**Your work:** In task_a_checkouts.py, complete repeated_loans_set(records).
Return a new list of IDs, not printed messages or the original dictionaries.
The supplied repeated_loans_scan already produces the required kind of report;
use it to understand the behavior while implementing the set-based approach.

1. Inspect CHECKOUTS in practice_data.py. loan_id defines identity; item is only
   a display label, so a changed label does not create a new loan.
2. Use sets to remember IDs already encountered and IDs already reported.
   Keep a list for the required reporting order.
3. Report an ID when its first repeat occurs. Later repeats must not add it again.
   For example, A, B, B, A reports B, A, rather than alphabetical order.
4. Run the application and complete test_a_report in test_practice.py.
   Its comments identify the required checks; keep test_a_empty as supplied.

**Finished when:** Both methods report **L20, L10, L30** from CHECKOUTS, each
once. Empty/all-unique inputs return an empty list; equal item names with different
IDs are distinct. Your A checks pass, and the input records remain unchanged.

**Understanding check:** What extra information do the sets store, and how does
that avoid repeatedly searching earlier records? No timings or counters required.

[Completed A output](sample_output/task_a.txt) / [image](sample_output/task_a.png)

## Task B - How Can a Visitor Reach the Studio?

**The problem:** A visitor needs a route through a community center. Some areas
may be closed, so a route must use only available connections and avoid closures.
We want the fewest connections under this map, which contains no walking times.

**Your work:** In task_b_center_routes.py, complete
find_center_route(graph, start, goal, blocked=()). Return an ordered list from
start to goal, or None if no permitted route exists.

1. Inspect CENTER: each dictionary key is an area, and its list names directly
   connected neighbors. Follow that list order when choices are tied.
2. Use BFS with the supplied deque import: the first area waiting is processed
   first. Remember the first area from which each new area was reached in a
   parents dictionary. Record that discovery before adding the area to the queue
   so cycles do not schedule it repeatedly or overwrite its first parent.
3. At the goal, use the supplied reconstruct_path helper. It follows those parent
   links to return one connected route, rather than the entire visit order.
4. Handle blocked endpoints with None; an open start equal to the goal returns
   a one-area list. Preserve the graph and blocked input, and keep validation.
5. Run the application and complete test_b_routes in the test file.

| Request | Expected result |
| --- | --- |
| Entry to Studio; all open | Entry -> Desk -> Passage -> Studio |
| Entry to Studio; Passage closed | Entry -> Gallery -> Hall -> Studio |
| Entry to Studio; Passage and Hall closed | None |
| Entry to disconnected Annex | None |
| Entry to Entry; open | ["Entry"] |
| Start or goal blocked | None |

**Finished when:** The application shows the two connected routes and the no-route
message, and your B checks pass. Both displayed routes have three connections;
the closure changes the route without necessarily making it longer.

**Understanding check:** Why does this find fewest connections, while being unable
to establish the fastest walking route?

[Completed B output](sample_output/task_b.txt) / [image](sample_output/task_b.png)

## Task C - Why Is the Reading Shortlist Wrong?

**The problem:** A reading tool should suggest resources matching a beginner's
Python interests. Its current output runs successfully but overlooks stronger
candidates and overstates some match scores.

**Your work:** In task_c_reading_rank.py, repair the two logic defects in
rank_readings(resources, profile, weights, k). Keep its existing result fields:
id, title, score, matched (sorted matching tags) and union_weight (the denominator).
k is the maximum number of returned suggestions, not the number to examine.

1. Run the supplied version and compare it with the expected results below.
2. Follow the intended rule: treat tags as sets; matched tags occur in both the
   resource and profile, while union tags occur in either. Score is the total
   matching-tag weight divided by the total weight of the complete union.
3. PROFILE contains python and beginner. beginner weighs 2; unspecified tags
   weigh 1. For P30, python + beginner contributes 3, while adding its tools tag
   makes the union weight 4. Its correct score is therefore 3/4, not 1.
4. Ensure every resource is scored before sorting by descending score and ascending
   ID for exact ties. Apply the k limit after sorting. Keep ranking_key and the
   supplied weight/limit checks; zero denominator means score 0.
5. Run the repaired application and complete test_c_scores. Check both the IDs
   selected and an independently calculated score, not just one matching output.

| Check | Correct result |
| --- | --- |
| Top two | P10 then P40; both score 1.000 |
| P30 score | 3 / 4 = 0.750 |
| P20 score | 1 / 3, displayed as 0.333 |
| All-candidate order | P10, P40, P30, P20 |

**Finished when:** These results and your C checks pass, including the reversed-input
tie check and k=0. Preserve the resources, profile, weights and supplied missing/None
handling; no new validation framework or interface is required.

**Understanding check:** Why does a strong tag match not prove that a resource is
accurate, well taught or effective for a particular learner?

[Completed C output](sample_output/task_c.txt) / [image](sample_output/task_c.png)

## Finish the Rehearsal

Set TEST_TASK to "ALL" and run test_practice.py after completing all three tasks.
All four test functions should now contain real checks and finish without errors.
Sample outputs show completed behavior; terminal colors need not match exactly.

Plan roughly 15 minutes for A, 20 for B, 20 for C, 10 for finishing checks and 5
for questions. This is an estimate, not a timed test. Begin after any AL09 recovery;
ask for help and use Thursday's supported preparation if you need longer.

This is a shorter rehearsal: the final also requires students to implement both
duplicate methods and path reconstruction, with a broader testing checklist.
Use the published final instructions for its full requirements. No additional
practice report or submission is needed.
