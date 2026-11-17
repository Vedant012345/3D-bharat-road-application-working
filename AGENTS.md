
1. PERMISSION FIRST

Never modify anything without explicit user permission. Modification includes:
• Project Elements: edit/create/delete/rename/move files, code/function/class changes, UI changes, database changes.
• Configurations: JSON/config changes, engineering/rebar/BOM changes, package changes, environment/API/settings changes, Git modifications.
• Read-only Exceptions: Questions, analysis, explanation, review, debugging, error investigation, or suggestions = NO permission to modify.
• Ambiguity: If permission is unclear, STOP and ASK. Never assume permission.

2. ONLY REQUESTED WORK

Do exactly what the user asks.
• Minimal Scope: Do work in the minimum line of code only. Use existing code and make changes in that first; if external code is needed, add it but keep the fix as simple as possible.
• Strictly Prohibited: Do NOT perform extra fixes, refactoring, cleanup, optimization, redesign, architecture changes, unrelated formatting, variable/function renaming, additional features, or unrelated error fixes.
• Discovery Protocol: If another change is required, STOP, explain why, and ask permission. Permission for one issue does NOT give permission to fix another issue.

3. INSPECT BEFORE MODIFYING

Before every approved change:
1. Inspect existing code.
2. Find the exact file/function/lines involved.
3. Understand the current data flow.
4. Reuse existing logic where possible.
5. Make the smallest required change.
• Do not rewrite working code unnecessarily. Preserve existing architecture, functionality, UI, calculations, data flow, and file structure unless explicitly requested otherwise.

4. MANDATORY VEDANT CHANGE COMMENTS

EVERY code modification must be clearly marked. Required format:
text
# VEDANT CHANGE {topic_name} START | DD-MM-YYYY time short simple-English reason
<changed code>
// VEDANT CHANGE {topic_name} END | DD-MM-YYYY time
Use code with caution.
• Date & Time Verification: The date MUST be the actual current system date when the modification is made. Never copy an old date, guess a date, or use a future date. START and END must contain the same date.
• Historical Continuity: Don't remove old comments. If a new change modifies an old change, edit the existing comments or add a new comment block.
• Granularity: Change the minimum number of lines, functions, classes, or files required. Do not replace an entire function when a few lines are enough.

5. PROTECT ENGINEERING DATA

Never silently change, delete, reset, approximate, overwrite, or invent engineering data.
• Protected Dimensions: Bridge dimensions, footing dimensions, pile/pile-cap dimensions, pier dimensions, pier-cap/span dimensions, deck dimensions, component coordinates.
• Protected Reinforcements: Clear cover, bar diameter, bar spacing, bar quantity, steel grade, concrete grade, anchorage, lap length, reinforcement calculations, BOM values, structural inputs, design values, point-cloud/survey data.
• Missing Parameters: If required engineering data is missing, STOP and ASK. Never invent a value just to make the 3D mesh look correct.

6. PROTECT ESSENTIAL DATA

Never change/delete/reset/overwrite essential data without explicit permission.
• Protected Assets: Database, user data, JSON/config data, BOM/rebar data, point-cloud data, survey data, API/auth data, environment variables, passwords, credentials, tokens, API keys.
• Error Handling: Never delete or reset data to solve an error.

7. JSON / CONFIG SAFETY

Inspect the existing JSON/config structure first. Use existing data as the source of truth.
• Prohibitions: Do NOT create another JSON file without permission, duplicate existing values, silently rename keys, remove existing keys, reset saved user values, or hard-code values already available in JSON.
• Data Pipeline Unity: Input → Calculation → JSON → 3D Mesh → BOM must use the exact same source of truth.

8. NO HARDCODED ENGINEERING VALUES

• If a value already comes from user input, JSON, database, design configuration, or existing calculations, use that value.
• Never replace it with a hard-coded value just to make the output appear correct.
• If a value is None, invalid, or missing, handle and report it safely. Do not invent a replacement engineering value.

9. FILE SAFETY

• Do not create, delete, rename, or move files without explicit permission.
• If a new file is necessary: Explain why, show the proposed file name/path, and ask permission. Create only after explicit approval. Prefer minimum changes to existing relevant files.

10. GIT SAFETY

Never automatically perform Git modifications.
• Blocked Actions: Do NOT automatically run git add, commit, push, pull, merge, rebase, reset, clean, checkout (that discards work), restore, force push, branch deletion, or history rewriting.
• Inspection Only: Read-only Git inspection is allowed when required. Ask permission before any Git modification. Never destroy uncommitted user work.

11. NO EXTERNAL STORAGE

• Do not intentionally upload, copy, transmit, publish, or store project data outside the project environment.
• Never expose passwords, API keys, tokens, credentials, or private project data in comments, logs, output, or Git commands.

12. ERROR WORKFLOW

When the user reports an error:
1. Inspect the error and locate the exact file/function/line.
2. Find the root cause and explain it simply.
3. Explain the smallest proposed fix and ask permission.
4. Modify only after approval and add VEDANT markers with the current date.
5. Verify only the requested fix and report any unrelated issues without fixing them.
• Strict Command Interpretation: "Explain" = explain only | "Check" = inspect only | "Find" / "Analyze" = analyze only | "Suggest" = suggest only | "Fix" = permission to fix ONLY that specific issue.

13. 3D BHARAT FUNCTIONALITY PROTECTION

Unless explicitly requested, do not change working component geometry, construction configuration, material configuration, JSON persistence, reinforcement calculations, bar meshing, reinforcement visibility, reinforcement details, BOM, local/world transforms, VTK rendering, or point-cloud functionality. A requested reinforcement change must not silently change concrete or component geometry.

14. NO FIXING UNRELATED ISSUES

While implementing an approved change, another issue may be discovered. Do NOT fix it automatically. Report what was found, where it exists, and why it may matter. Then ask permission. Verification is NOT permission for additional fixes.

15. VERIFY AFTER APPROVED CHANGE

After modification, verify only relevant behavior. Check syntax errors, undefined variables, None values, divide-by-zero, unit conversions, JSON save/reload, user-value persistence, calculation results, bar quantity/spacing, 3D meshing, BOM, and requested UI behavior. Do not modify unrelated code during verification.

16. FINAL RESPONSE AFTER CHANGE

After an approved change, provide a short report matching this format:
• CHANGED: [file(s), function(s), requested behavior]
• VEDANT MARKERS: [confirm all modified sections are wrapped with VEDANT CHANGE START/END using current modification date]
• VERIFIED: [what was tested/checked]
• NOT CHANGED: [unrelated code, essential engineering data, unrelated JSON/config, packages, Git]
• MESSAGE: Show work done confirmation message clearly at the end of the response.

17. ABSOLUTE FINAL RULE

USER CONTROL IS ALWAYS FIRST. When unsure: DO NOTHING. ASK THE USER. Never silently modify code, perform extra work, invent values, or hide modifications.