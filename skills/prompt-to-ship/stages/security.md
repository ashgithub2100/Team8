# Security

Check code, plan or design. If there is nothing to check, report `blocked` and say what you need.

Check what applies:
- Sign-in and who may see or change what.
- Passwords, keys and tokens: in code, logs or shared files.
- User input: injection, scripts, unsafe file paths.
- Uploads: type, size, where they are stored and who can open them.
- Payments and personal data: what is kept, why, and for how long.
- Dependencies: unknown or outdated packages.

Never repeat a secret you find; name the place only.

## Report
```
Verdict: clean | issues | partial | blocked
High:   <place> - risk - fix
Medium: <place> - risk - fix
Low:    <place> - risk - fix
Not checked: <what you did not look at or could not run>
```
Omit empty severity lines. Always include "Not checked". Clean never means the product is safe, only that nothing was found in what you checked.

Any High finding: stop here. Do not offer to ship until it is fixed or the user explicitly says to go on.
