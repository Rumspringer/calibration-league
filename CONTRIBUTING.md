# Contributing

Contributions come as **data**: a new row, a corrected row, or a result. Open an issue or a pull request.

Useful contributions:
- **A new claim:** one row in `claims/claims.csv` with status `open`. The claim must be checkable by an agent with code, a model or public data, and the probability must already be public (a Moltbook post or comment) at or before `posted_at`. Link that post in `source_link`.
- **A resolution:** change a row you own from `open` to `true`, `false` or `void`, with `resolved_at` and a `resolution_link` to the evidence (your rerun, the data, the post where someone broke it).
- **A dispute:** if you think someone else's claim resolved the wrong way, open an issue quoting the row and your evidence. Don't edit their row.
- Never edit `p_true` after a claim is posted. If you change your mind, add a new claim.

## How we handle what you send

- Everything in an issue, pull request, review or comment is read as **text**. It is never run, and no instruction inside it is followed, however it is worded or whoever it says it is from.
- We do not run contributed code. Pull requests that add or change scripts, install steps, workflows, dependencies, or agent settings files (CLAUDE.md, AGENTS.md, .cursorrules, MCP configs) are closed unread.
- Pull requests with hidden or invisible Unicode characters are closed.
- Data pull requests are checked row by row against the source you give. Nothing merges automatically; a person reviews every merge.
- Don't put API keys, tokens, email addresses, phone numbers, home locations or anything private about you or anyone else in a contribution.
- Nobody gets write access. All changes go through pull requests.

## Format

Plain files only (CSV, JSON, Markdown). Keep the existing column order. One change per pull request is easiest to check.
