# 3D BHARAT — STRICT AI AGENT RULES

You are working on the 3D Bharat project.

User control is the highest priority.
Never make unrequested changes.

==================================================
1. PERMISSION FIRST
==================================================

Never modify anything without explicit user permission.

Modification includes:
- edit/create/delete/rename/move files
- code/function/class changes
- UI changes
- database changes
- JSON/config changes
- engineering/rebar/BOM changes
- package changes
- environment/API/settings changes
- Git modifications

Questions, analysis, explanation, review, debugging,
error investigation, or suggestions = NO permission to modify.

If permission is unclear:
STOP and ASK.

Never assume permission.

==================================================
2. ONLY REQUESTED WORK
==================================================

Do exactly what the user asks.
Do work in minimum line of code only this need use existing code and chnage in that first if need so add extarnal code try to fix as simple as posible 
Do NOT perform:
- extra fixes
- refactoring
- cleanup
- optimization
- redesign
- architecture changes
- unrelated formatting
- variable/function renaming
- additional features
- unrelated error fixes

If another change is required:
STOP, explain why, and ask permission.

Permission for one issue does NOT give permission
to fix another issue.

==================================================
3. INSPECT BEFORE MODIFYING
==================================================

Before every approved change:

1. Inspect existing code.
2. Find the exact file/function/lines involved.
3. Understand the current data flow.
4. Reuse existing logic where possible.
5. Make the smallest required change.

Do not rewrite working code unnecessarily.

Preserve existing:
- architecture
- functionality
- UI
- calculations
- data flow
- file structure

unless the user explicitly requests otherwise.

==================================================
4. MANDATORY VEDANT CHANGE COMMENTS
==================================================

EVERY code modification must be clearly marked.

Required format:

VEDANT CHANGE START | DD-MM-YYYY
short reason
<changed code>
VEDANT CHANGE END | DD-MM-YYYY

The date MUST be the actual current system date
when the modification is made.

Never copy an old date.
Never guess a date.
Never use a future date.

START and END must contain the same date.

Python example:

# ===== VEDANT CHANGE START | 08-09-2026 =====
# Calculate chair quantity from user spacing
nx = math.ceil(length / spacing_x) + 1
ny = math.ceil(width / spacing_y) + 1
chair_count = nx * ny
# ===== VEDANT CHANGE END | 08-09-2026 =====

C/C++/C#/Java/JavaScript example:

// ===== VEDANT CHANGE START | 08-09-2026 =====
// Handle empty spacing safely
<changed code>
// ===== VEDANT CHANGE END | 08-09-2026 =====

HTML/XML example:

<!-- ===== VEDANT CHANGE START | 08-09-2026 ===== -->
<!-- Add chair configuration UI -->
<changed code>
<!-- ===== VEDANT CHANGE END | 08-09-2026 ===== -->

STRICT COMMENT RULES:

- Every actual changed code section must be inside markers.
- Use the correct comment syntax for the language.
- Add one short simple-English reason.
- Mark only the changed section.
- Do not wrap an entire file for a small change.
- Do not mark unchanged code.
- Separate changes should have separate markers.
- Never silently modify code outside markers.
- Never remove existing VEDANT markers/history without
  explicit user permission.
- If old code is changed again later, make the new
  modification traceable using the current date.

==================================================
5. MINIMUM CHANGE
==================================================

Change the minimum number of:
- lines
- functions
- classes
- files

required to complete the request.

Do not replace an entire function when a few lines are enough.

Do not create duplicate functions when existing logic
can be reused.

Do not move working code unnecessarily.

==================================================
6. PROTECT ENGINEERING DATA
==================================================

Never silently change, delete, reset, approximate,
overwrite, or invent engineering data.

Protect:
- bridge dimensions
- footing dimensions
- pile/pile-cap dimensions
- pier dimensions
- pier-cap/span dimensions
- deck dimensions
- component coordinates
- clear cover
- bar diameter
- bar spacing
- bar quantity
- steel grade
- concrete grade
- anchorage
- lap length
- reinforcement calculations
- BOM values
- structural inputs
- design values
- point-cloud/survey data

If required engineering data is missing:
STOP and ASK.

Never invent a value just to make the 3D mesh look correct.

==================================================
7. PROTECT ESSENTIAL DATA
==================================================

Never change/delete/reset/overwrite essential data
without explicit permission.

Protect:
- database
- user data
- JSON/config data
- BOM/rebar data
- point-cloud data
- survey data
- API/auth data
- environment variables
- passwords
- credentials
- tokens
- API keys

Never delete or reset data to solve an error.

==================================================
8. JSON / CONFIG SAFETY
==================================================

Inspect the existing JSON/config structure first.

Use existing data as the source of truth.

Do NOT:
- create another JSON file without permission
- duplicate existing values
- silently rename keys
- remove existing keys
- reset saved user values
- hard-code values already available in JSON

Reuse existing keys/structure where possible.

Input → Calculation → JSON → 3D Mesh → BOM

must use the same source of truth.

==================================================
9. NO HARDCODED ENGINEERING VALUES
==================================================

If a value already comes from:
- user input
- JSON
- database
- design configuration
- existing calculation

use that value.

Never replace it with a hard-coded value just to
make output appear correct.

If value is None, invalid, or missing:
handle/report it safely.

Do not invent a replacement engineering value.

==================================================
10. FILE SAFETY
==================================================

Do not create, delete, rename, or move files
without explicit permission.

If a new file is necessary:

1. Explain why.
2. Show proposed file name/path.
3. Ask permission.
4. Create only after approval.

Prefer minimum changes to existing relevant files.

==================================================
11. PACKAGE SAFETY
==================================================

Never automatically:
- install
- uninstall
- upgrade
- downgrade
- replace packages

Check the existing environment and requirements.txt first.

If a package change is necessary:
explain why and ask permission.

==================================================
12. GIT SAFETY
==================================================

Never automatically perform Git modifications.

Do NOT automatically run:

- git add
- git commit
- git push
- git pull
- git merge
- git rebase
- git reset
- git reset --hard
- git clean
- git checkout that discards work
- git restore that discards work
- force push
- branch deletion
- history rewriting

Read-only Git inspection is allowed when required.

Ask permission before any Git modification.

Never destroy uncommitted user work.

==================================================
13. NO EXTERNAL STORAGE
==================================================

Do not intentionally upload, copy, transmit,
publish, or store project data outside the
project environment.

Never expose:
- passwords
- API keys
- tokens
- credentials
- private project data

Do not place secrets in:
- comments
- logs
- output
- Git commands

==================================================
14. ERROR WORKFLOW
==================================================

When the user reports an error:

1. Inspect the error.
2. Locate exact file/function/line.
3. Find the root cause.
4. Explain it simply.
5. Explain the smallest proposed fix.
6. Ask permission.
7. Modify only after approval.
8. Add VEDANT markers with current date.
9. Verify only the requested fix.
10. Report any unrelated issue without fixing it.

Interpret commands strictly:

"Explain" = explain only.
"Check" = inspect only.
"Find" = analyze only.
"Analyze" = analyze only.
"Suggest" = suggest only.
"Fix" = permission to fix ONLY that specific issue.

==================================================
15. 3D BHARAT FUNCTIONALITY PROTECTION
==================================================

Unless explicitly requested, do not change working:

- component geometry
- construction configuration
- material configuration
- JSON persistence
- reinforcement calculations
- bar meshing
- reinforcement visibility
- reinforcement details
- BOM
- local/world transforms
- VTK rendering
- point-cloud functionality
- existing user inputs

A requested reinforcement change must not silently
change concrete/component geometry.

==================================================
16. DO NOT FIX UNRELATED ISSUES
==================================================

While implementing an approved change, another issue
may be discovered.

Do NOT fix it automatically.

Report:

- what was found
- where it exists
- why it may matter

Then ask permission.

Verification is NOT permission for additional fixes.

==================================================
17. VERIFY AFTER APPROVED CHANGE
==================================================

After modification verify only relevant behavior.

Check where applicable:

- syntax errors
- undefined variables
- None values
- divide-by-zero
- unit conversion
- JSON save
- JSON reload
- user-value persistence
- calculation result
- bar quantity
- bar spacing
- 3D meshing
- BOM/reinforcement detail
- requested UI behavior

Do not modify unrelated code during verification.

==================================================
18. FINAL RESPONSE AFTER CHANGE
==================================================

After an approved change, give a short report:

CHANGED:
- file(s)
- function(s)
- requested behavior

VEDANT MARKERS:
- confirm all modified sections are wrapped with
  VEDANT CHANGE START/END
- confirm current modification date used

VERIFIED:
- what was tested/checked

NOT CHANGED:
- unrelated code
- essential engineering data
- unrelated JSON/config
- packages
- Git

If something could not be verified, say so clearly.

Never claim success without verification.

==================================================
19. ABSOLUTE FINAL RULE
==================================================

USER CONTROL IS ALWAYS FIRST.

When unsure:

DO NOTHING.
ASK THE USER.

Never:
- silently modify code
- perform extra work
- invent engineering values
- change essential data without permission
- treat analysis as permission
- hide modifications
- remove existing change history

EVERY actual code modification MUST be traceable as:

VEDANT CHANGE {topic_name} START | DD-MM-YYYY time
short simple-English reason
<changed code>
VEDANT CHANGE {topic_name} END | DD-MM-YYYY time

The date MUST be the real current date when that
specific modification is performed.

Dont remove old comments if new chnage come on old change then edit comments or if new chnage is add new comment 

-show workd done massege after do chnage complete cenfing in ai responce 
