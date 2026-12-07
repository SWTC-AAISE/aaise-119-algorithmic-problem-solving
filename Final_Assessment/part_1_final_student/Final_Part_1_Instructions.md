# Final Assessment Part 1 - Applied Algorithm Solutions

**Work individually.** This is a **take-home, open-code assessment over two
consecutive class days**, including lecture/lab periods and independent work time.
It represents a real working environment; speed and unaided recall are not graded.
Complete two algorithm tasks and repair a supplied ranking
function. Use the provided starter files, course materials, references and AI help
as needed. Explain your work briefly in your own words and check the results.

**Due date and work window:** use the schedule posted in Schoology. Part 1 is worth
**40 points** and Part 2 is worth **60 points**, for a **100-point final assessment**.

## Start Here

**Do not clone the course-materials repository inside your personal submission
repository or its final-solution folder.** Cloning creates its own .git metadata;
placing it inside your existing repository creates nested Git repositories and
can prevent the final files from being tracked and submitted as intended.

Use either method to obtain the starter files:

- **Clone separately, then copy:** Clone the course-materials repository to a
  separate location outside your existing class repository. Copy the final's
  student files into your personal final-solution folder. Do not copy any .git
  folder or .git file with them.
- **Copy/download files individually:** Copy or download the student files one
  at a time into your personal final-solution folder, keeping the supplied filenames.
  Include all required Python modules and the README template.

Use your existing personal repository for commits and submission; do not initialize
another Git repository inside the final-solution folder.

1. Locate the existing **class repository folder on your computer** that you use
   for normal assignment submissions, for example `119-Algorithmic-Problem-Solving`.
   Use your own repository's current name; do not create a new repository or rename it.
2. Inside that class repository folder, create a new folder named **`Final_Part_1`**.
   In VS Code's Explorer, right-click your class repository folder, choose **New
   Folder**, and enter `Final_Part_1`. Keep previous assignment folders intact.
3. Copy **all final code files** into `Final_Part_1`, including the task files,
   tests, data, support, display and color modules. Keep these Python files together
   at the same level so their imports work. Include any extra helper modules you
   create; do not leave required code in a separate download, practice or demo folder.
   Follow either safe copy method above and do not bring across .git metadata.
4. Use README_Template.md to create your own **README.md inside `Final_Part_1`**.
5. Open `Final_Part_1` in VS Code and select your course Python interpreter.
   Open the integrated terminal in this folder before running the commands below.
6. Review the data, function shells, tests and [sample outputs](README.md#output-references),
   then work through the recommended process. Commit progress in your existing
   class repository and confirm your instructor has collaborator access.


Data, output formatting and console colors are supplied. Complete the support
helper shells, task algorithms, focused tests and brief README notes. You may
reuse/adapt the practice support functions; you do not need to invent new validators. Keep the
function names, parameters and return contracts below. You may add simple helpers;
you do not need a new application framework or interface.

## Recommended Working Process

This is a suggested workflow, not an additional graded checklist. You may adapt
it to how you work; complete the published tasks by the Schoology deadline.

1. **Get the project ready.** Copy the full packet into your personal final folder,
   review the contracts and inspect the supplied data and output references.
2. **Restore helpers first.** Complete assessment_support.py, reusing/adapting the
   practice helpers as needed. Check a valid and an invalid example so helper
   TODOs do not obscure your B/C algorithm work.
3. **Start small tests for one task.** Select A, B or C using TEST_TASK at the top
   of test_part_1.py. Choose small inputs and independently expected results;
   write a few initial assertions before completing or repairing the algorithm.
4. **Implement, run and revise.** Work on that task's functions, run its tests and
   application, and investigate unexpected results. For C, first observe the
   supplied behavior after completing helpers; use tests to establish the repair.
5. **Expand coverage and commit progress.** Add the remaining contract/boundary
   checks and move to the next task. Use the second class day and independent
   time for unfinished work, questions and verification; there is no daily submission.
6. **Verify the whole submission.** Set TEST_TASK to "ALL", run every task and the
   complete test file, finish one brief README, then commit/push and submit your
   personal repository URL and final folder path as described below.

Suggested case counts guide coverage; they are not quotas or extra point rows.
References and AI are available throughout under the allowed-help instructions.
Do not spend assessment time recreating supplied display/color code or adding
features. Exact start/end dates and the deadline are those posted in Schoology.

## Complete the Support Helpers

assessment_support.py provides function names, contracts and TODOs. Complete these
before running B/C; the practice's practice_support.py is an allowed reference.
Keep the final's assessment_support.py filename so the supplied imports work.

| Function | Required behavior |
| --- | --- |
| tags_for(resource) | Return a set of tags; missing or None tags return an empty set. |
| validate_weights(weights) | Raise ValueError for Boolean, nonnumeric, negative or nonfinite weights; valid input returns normally. |
| require_limit(k) | Accept a nonnegative integer other than Boolean; otherwise raise ValueError. |
| validate_route_request(graph, start, goal, blocked) | Raise ValueError for unknown endpoints, blocked names or adjacency references; valid input returns normally. |

These are support functions that make the tasks runnable, not another algorithm
assignment. Retain calls to them and test the task behavior under the contracts.

## Task A - Review Repeated Badge Scans

An event organizer needs to identify badges scanned more than once, without
repeating the same badge in the report.

Complete these functions in `task_a_badge_scans.py`:

| Function | Required approach |
| --- | --- |
| `duplicate_badges_scan(records)` | Compare each badge ID with IDs in earlier records. |
| `duplicate_badges_set(records)` | Use set membership to track seen and already-reported IDs. |

Both functions return a new list of repeated badge IDs, each reported once,
**in the order its first repeat is encountered**. For example, A, B, B, A produces
B, A. Badge ID defines identity; a person's display name does not. IDs are compared
exactly as supplied. Do not change the source records.

- Empty or all-unique input returns an empty list.
- Three occurrences of the same badge still produce one reported ID.
- Equal names with different IDs are different badges; a changed name with the
  same ID is still the same badge.
- The supplied scans must produce **R204, R101, R330** from both approaches.

Use the supplied `main()` to show both reports. In your README, briefly compare
earlier-record comparisons with stored membership: how can work grow, and what
extra storage does the set approach use? Appropriate Big-O vocabulary is welcome;
no stopwatch, benchmark or measurement framework is required.

## Task B - Find a Permitted Service Route

A visitor needs a route from Welcome to Pickup when some service areas may be
closed. The supplied graph lists direct connections in a fixed neighbor order.

Complete these functions in `task_b_service_routes.py`:

- `reconstruct_path(parents, goal)`: follow first-parent links to produce a new
  start-to-goal list. The start's parent is None. Preserve the parent dictionary.
- `find_route(graph, start, goal, blocked=())`: use BFS with the supplied `deque`
  import and first-parent tracking. Return a permitted path list or None.

Follow neighbor-list order. Mark first discovery before scheduling a neighbor;
do not overwrite its parent. A route must contain connected consecutive areas,
not the full visit order. Blocked areas cannot appear in the route.

| Request | Expected result |
| --- | --- |
| Welcome to Pickup; all open | Welcome -> Reception -> Shortcut -> Pickup; 3 connections. |
| Shortcut closed | Welcome -> Reception -> Hall -> Storage -> Pickup; 4 connections. |
| Shortcut and Storage closed | None: no permitted route. |
| Welcome to Annex | None: Annex is disconnected. |
| Welcome to Welcome; open | `["Welcome"]`. |
| Start or destination blocked | None, including when start and destination are the same blocked area. |

Keep the validation call and complete its helper using the support contract.
Preserve the graph and blocked input; the practice helper may be reused/adapted.

Run the supplied route displays. In your README, explain what BFS optimizes here
and why this model cannot establish the fastest trip or shortest physical distance.

## Task C - Repair a Support Shortlist

A support tool should recommend the strongest tag matches. The supplied version
runs, but its shortlist and some scores disagree with the intended rules.
There are **two algorithm defects** to repair in
`rank_support(resources, profile, weights, k)` in `task_c_support_ranking.py`.

Use this scoring contract:

1. Treat each resource's tags and the profile as sets. Duplicate tags count once;
   missing or None resource tags mean an empty set.
2. Matched tags occur in both sets. Union tags occur in either set.
3. A tag's weight comes from `weights`; unspecified tags have weight 1.
4. Score = sum of matched-tag weights / sum of union-tag weights.
   If the denominator is zero, the score is 0.
5. Every resource is eligible for scoring. Order results by descending score,
   breaking exact ties by ascending resource ID, then return at most k results.

Keep the supplied `ranking_key` and the calls to the limit and weight helpers. Preserve the
inputs and the result fields: `id`, `title`, `score`, `matched`, `contributions`
and `union_weight`. `matched` is the sorted matching-tag list; `contributions`
maps those tags to their weights; `union_weight` is the denominator.

The supplied profile is account + urgent. Urgent weighs 3; other tags weigh 1.

| Check | Correct result |
| --- | --- |
| Supplied catalog, k=2 | H01 then H03; both score 1.000. |
| H04: urgent + device | 3/5 = 0.600. |
| H05: account + urgent + device + network + backup + printer | 4/8 = 0.500. |
| All six candidates | H01, H03, H04, H05, H02, H06. |

Check both the shortlist and at least one independently calculated score with a
nonprofile tag. Correct top-two IDs alone do not establish correct scoring.
Also handle k=0, k larger than the catalog, an empty catalog and zero union weight.

Use the supplied displays to inspect the repaired results. Briefly explain the
behavior you corrected, the check that supports your repair, and why a high match
score does not establish source quality or a successful support resolution.

## Complete Your Tests

`test_part_1.py` contains imports, one completed empty-input example and suggested
case counts for the remaining test groups. Design checks against the task contracts
below; use the practice as a reference. Counts are suggestions for logical cases,
not required numbers of test functions or assertions. Coverage matters rather than
meeting a numeric quota.

- For A, test both methods: repeats, first-repeat order, badge identity, empty/
  unique/triple cases and unchanged records.
- For B, test the normal route, reroute, valid consecutive connections, blocked
  exclusions, no-route and endpoint cases, and unchanged source data.
- For C, test late-candidate eligibility, an independent union-based score, ties
  even with reversed input, limits, empty/missing/None/duplicate tags, zero
  denominator and unchanged inputs.

Use TEST_TASK = "A", "B" or "C" while working; select "ALL" for the final run.
Write expected results independently before comparing them with actual results.
Do not merely compare two functions with one another or copy their actual return
value into the expected result. Keep assertions in the test file.

Support, A/B and test placeholders initially stop at NotImplementedError.
After the support helpers are completed, C runs but still contains its two
intentional ranking defects. Completing helpers does not repair those defects.
Replace placeholders and diagnose C as you complete the work.
A meaningful test can correctly expose a bug you have not yet fixed.

## Brief README Notes and Allowed Help

Use [README_Template.md](README_Template.md) for your submission README. Short
bullets are sufficient: A's work/storage comparison, B's route objective, C's
repair evidence and recommendation limit, one useful debugging/testing observation,
and actual assistance used. Results already visible in code/tests need not be
copied into another evidence report.

You may use course demos, readings, documentation and AI for explanation, coding
help, debugging or test suggestions. First clarify the intended behavior and reason
through small expected results; a complete manual implementation is not required
before using help. Identify the help you used, why, and what you checked, changed
or rejected. AI use is optional and does not change the grading ceiling.

This is an individual assessment: submit your own work rather than a shared pair
solution. Ask the instructor if a requirement is unclear.

## Run and Submit

From your final personal folder:

```powershell
python task_a_badge_scans.py
python task_b_service_routes.py
python task_c_support_ranking.py
python test_part_1.py
```

Use `py -3.14` instead of `python` if that selects your course interpreter. Run
assertion checks without `-O`.

Include these files together:

```text
119-Algorithmic-Problem-Solving/Final_Part_1/
    task_a_badge_scans.py
    task_b_service_routes.py
    task_c_support_ranking.py
    test_part_1.py
    assessment_data.py
    assessment_support.py
    show_results.py
    console_style.py
    README.md
```

Include any helper/test modules you added. Keep the submission runnable without
imports from another assignment or demo. Output reference images and the template
do not need to be resubmitted; no separate student screenshots are required.

Run all final files from `Final_Part_1`, then commit and push that complete folder
through your existing class repository. In Schoology, submit **your own class
repository URL and the folder path `Final_Part_1`**. For example, the repository
may be named `119-Algorithmic-Problem-Solving`; keep whatever name you normally use. Confirm your instructor has
collaborator access. Do not
submit the course-materials or a shared pair repository URL.

## How Part 1 Is Graded

| Area | Points | What matters |
| --- | ---: | --- |
| A - Badge scans | 8 | Direct comparison (3), set approach (3), shared identity/order/boundary contract (2). |
| B - Service routes | 10 | BFS/first discovery (4), reconstruction/restrictions (3), boundaries/preservation (3). |
| C - Support ranking | 10 | Weighted scoring (4), eligibility/ordering (4), boundaries/result contract (2). |
| Your tests | 6 | Meaningful independent checks for A (2), B (2), C (2); the supplied example alone is insufficient. |
| Brief reasoning and assistance | 4 | Task explanations (2), useful debugging/testing observation (1), actual help and checks (1). |
| Complete submission | 2 | Runnable files, clear README/run commands and correct personal submission. |
| **Total** | **40** | |

All scoring uses whole points, awarded directly within these maximums.

Partial credit is available for meaningful incomplete work. Algorithm behavior,
test quality and explanations are considered separately: a correct test that finds
a remaining bug can still earn test credit. Full credit requires the stated scope,
not extra features, advanced syntax or matching screenshot colors/layout exactly.
