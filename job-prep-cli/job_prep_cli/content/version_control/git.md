# Git and Version Control

Git fluency is assumed for every 15-20 LPA role - interviewers ask both direct questions and expect clean git habits in take-homes and on-the-job discussions. This note covers commands, branching strategy and collaboration workflows.

## Core commands

- `git init`, `git clone`, `git status`, `git log`.
- `git add <file>` (stage), `git commit -m "..."` (snapshot), `git push` / `git pull` (remote sync), `git fetch` (download without merge).
- `git branch <name>` / `git checkout <name>` / `git switch`, `git merge`, `git rebase`.
- `git stash` (park uncommitted work), `git cherry-pick <sha>` (apply one commit), `git revert <sha>` (undo safely), `git reset` (move HEAD).
- `git diff`, `git show`, `git blame` - inspecting history.

## Branching strategies

- **Git Flow**: `main` + `develop` + feature/release/hotfix branches. Predictable for releases; heavier ceremony.
- **GitHub Flow**: short-lived feature branches off `main`, PR + review, merge. Simple and fast - most startups use this.
- **Trunk-based**: everyone merges small changes to `main` frequently behind feature flags. Enables CI/CD and is favored by high-scale teams.

Know one strategy deeply (recommend GitHub Flow for interviews) and why trunk-based exists.

## Pull requests and code reviews

- A PR bundles a branch of changes for review: description with context, tests, screenshots where relevant.
- Keep PRs small and focused - one logical change each; big PRs get superficial reviews.
- Review checklist: correctness, tests, edge cases, performance, naming, security, no dead code.
- Resolve conflicts on the branch (rebase or merge main in), then re-run tests.

## Rebase vs merge

- `merge` preserves history with merge commits; `rebase` replays your commits on top of the target - linear history, but rewrites your commit SHAs.
- Golden rule: never rebase shared/public branches.
- Interactive rebase (`git rebase -i`) squashes and reorders commits before a PR.

## Common interview questions

- Difference between `git merge` and `git rebase`?
- How do you undo a commit that is already pushed? (`git revert` - never force-push shared history)
- What is the difference between `HEAD`, `index` (staging) and working tree?
- How do you resolve a merge conflict?
- What is `git fetch` vs `git pull`? (`pull = fetch + merge`)

## Tips and edge cases

- Write atomic commits with imperative messages ("Fix login redirect", not "fixed stuff").
- Use `.gitignore` for secrets and build artifacts; never commit `.env` files.
- If you accidentally commit a secret: rotate it immediately and rewrite history only if the branch is private.
- Always pull/rebase before pushing to avoid merge conflicts with teammates.

## Further Reading

- [Git Documentation - git-scm](https://git-scm.com/doc) - Official book and references.
- [Git Tutorials - Atlassian](https://www.atlassian.com/git/tutorials) - Merge vs rebase explained clearly.
- [GitHub Flow - Docs](https://docs.github.com/en/get-started/using-github/github-flow) - The simple branching model.
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) - Commit message convention used at scale.
