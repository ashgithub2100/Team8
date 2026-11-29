# Review

Check the work that exists: code, plan or design. If there is nothing to check, report `blocked` and say what you need.

Look for, in this order:
1. Wrong behaviour, including empty input, errors and edge cases.
2. Missing tests for changed behaviour.
3. Needless complexity.

Report only problems you can point to. Do not invent findings.

## Report
```
Verdict: clean | issues | partial | blocked
High:   <place> - problem - fix
Medium: <place> - problem - fix
Low:    <place> - problem - fix
Not checked: <what you did not look at or could not run>
```
Omit empty severity lines. Always include "Not checked". A clean verdict covers only what you checked.

Any High finding: stop here. Do not offer to ship until it is fixed or the user explicitly says to go on.
