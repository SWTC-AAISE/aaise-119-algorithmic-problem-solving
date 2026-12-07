# Final Part 1 - Starter and Output References

Start with the [Part 1 instructions](Final_Part_1_Instructions.md) for the task
contracts, grading summary and submission steps. Use
[README_Template.md](README_Template.md) as your final submission README.

This is an individual two-day take-home/open-code assessment with class and
independent work time; use the Schoology deadline. Complete the support shells
and algorithm tasks. Data, console colors and
readable reports are supplied; practice support functions may be reused/adapted. Keep the published function
names and parameters so your work can be checked consistently.

**Getting the files:** Do not clone the course-materials repository inside your
personal submission repository. Clone to a separate location and copy the student
files across without .git metadata, or copy/download the files individually.
See [Start Here](Final_Part_1_Instructions.md#start-here) for the complete setup steps.

## Files to Complete

| File | Your work |
| --- | --- |
| `assessment_support.py` | Complete helper TODOs using the practice as needed. |
| `task_a_badge_scans.py` | Implement direct-comparison and set-supported duplicate reports. |
| `task_b_service_routes.py` | Implement BFS, first-parent reconstruction and blocked-area handling. |
| `task_c_support_ranking.py` | Repair the supplied ranking against the assessment contract. |
| `test_part_1.py` | Write focused assertions using suggested case counts and the task contracts. |

The linked assessment instructions define the contracts and submission requirements;
this folder supplies working surroundings rather than completed algorithms.
Keep `assessment_data.py`, `assessment_support.py`, `show_results.py` and
`console_style.py` beside your task files. No additional packages are needed.

## Run and Check

From this folder in a terminal:

```powershell
python task_a_badge_scans.py
python task_b_service_routes.py
python task_c_support_ranking.py
python test_part_1.py
```

Support helpers, A and B initially stop with NotImplementedError. Complete the
helper TODOs before running B/C. C then runs but produces intentionally incorrect
ranking results; diagnosing and repairing it remains your Task C work.

The test file has one completed example and suggested case counts for the
remaining groups; use the task contracts and practice to design the checks. That example runs once you implement the Task A functions. Replace the
remaining test placeholders with your checks; leaving them unfinished stops the
run rather than reporting success. Do not run assertion checks with `python -O`.
Set TEST_TASK to "A", "B" or "C" at the top of test_part_1.py while working.
Set it to "ALL" for the complete check before submission. The instructions include
a recommended helpers -> initial tests -> implementation/repair -> verification workflow.
Use independently expected results, including a score calculation for C; agreement
between two functions or a plausible-looking display does not establish correctness.
Several related cases can share a small test. There is no fixed test-count quota.

## Output References

These images show actual captured Python solution output rendered in a readable
console reference layout. The adjacent text files contain the same output.
They illustrate results and helpful presentation, not a pixel-perfect grading target.
Console colors depend on your terminal; redirected output can be plain text.

- [Task A: badge scan review](sample_output/task_a.png) ([text](sample_output/task_a.txt)).
- [Task B: service routes](sample_output/task_b.png) ([text](sample_output/task_b.txt)).
- [Task C: repaired support shortlist](sample_output/task_c.png) ([text](sample_output/task_c.txt)).

Create a `Final_Part_1` folder inside your existing class repository folder
(for example, `119-Algorithmic-Problem-Solving`). Place all task, test, data,
support, display/color and added helper code files together in that folder,
along with your personal README.md. Keep your repository's current name and
submit the complete runnable folder through that existing repository. Add your instructor
as a collaborator if they do not already have access. Include your completed tests and
brief README observations, assumptions/limits, useful debugging evidence and actual
AI/reference use and justification. Use your personal repository URL in Schoology.
