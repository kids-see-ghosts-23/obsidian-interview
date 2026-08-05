# Git and Version Control

## Table of Contents

- [Core commands](#core-commands)
- [The three areas (the mental model)](#the-three-areas-the-mental-model)
- [Branching strategies](#branching-strategies)
- [Pull requests and code reviews](#pull-requests-and-code-reviews)
- [Rebase vs merge](#rebase-vs-merge)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Git fluency is assumed for every 15-20 LPA role - interviewers ask both direct questions and expect clean git habits in take-homes and on-the-job discussions. This note covers commands, branching strategy and collaboration workflows. Think of git as a time machine for code: every commit is a checkpoint, branches are parallel timelines, and merging is how timelines rejoin.

## Core commands

- `git init`, `git clone`, `git status`, `git log`.
- `git add <file>` (stage), `git commit -m "..."` (snapshot), `git push` / `git pull` (remote sync), `git fetch` (download without merge).
- `git branch <name>` / `git checkout <name>` / `git switch`, `git merge`, `git rebase`.
- `git stash` (park uncommitted work), `git cherry-pick <sha>` (apply one commit), `git revert <sha>` (undo safely), `git reset` (move HEAD).
- `git diff`, `git show`, `git blame` - inspecting history.

## The three areas (the mental model)

The working tree (your edits), the index/staging area (what you have `git add`ed), and HEAD (the last commit). `git diff` shows tree vs index; `git diff --cached` shows index vs HEAD; `git status` shows all of it. Interviewers ask about these three areas to check you understand git's model, not just the commands.

## Branching strategies

- **Git Flow**: `main` + `develop` + feature/release/hotfix branches. Predictable for releases; heavier ceremony.
- **GitHub Flow**: short-lived feature branches off `main`, PR + review, merge. Simple and fast - most startups use this.
- **Trunk-based**: everyone merges small changes to `main` frequently behind feature flags. Enables CI/CD and is favored by high-scale teams.

Know one strategy deeply (recommend GitHub Flow for interviews) and why trunk-based exists. The branch model you describe should match the CI/CD story — see [CI/CD](../cloud_devops/ci_cd.md).

## Pull requests and code reviews

- A PR bundles a branch of changes for review: description with context, tests, screenshots where relevant.
- Keep PRs small and focused - one logical change each; big PRs get superficial reviews.
- Review checklist: correctness, tests, edge cases, performance, naming, security, no dead code.
- Resolve conflicts on the branch (rebase or merge main in), then re-run tests.

The review checklist is also the checklist you use when your own take-home or project code is reviewed — the discipline transfers to [project architecture](../projects/project_architecture.md).

## Rebase vs merge

- `merge` preserves history with merge commits; `rebase` replays your commits on top of the target - linear history, but rewrites your commit SHAs.
- Golden rule: never rebase shared/public branches.
- Interactive rebase (`git rebase -i`) squashes and reorders commits before a PR.

The interview answer: merge = non-destructive, preserves the full story; rebase = linear, cleaner history, but dangerous on shared branches. "Squash on merge" (GitHub) gives the linearity without the danger.

## Common Interview Questions

- Difference between `git merge` and `git rebase`?
- How do you undo a commit that is already pushed? (`git revert` - never force-push shared history)
- What is the difference between `HEAD`, `index` (staging) and working tree?
- How do you resolve a merge conflict?
- What is `git fetch` vs `git pull`? (`pull = fetch + merge`)

## Common mistakes beginners make

- `git push --force` on shared branches (destroys teammates' work).
- Committing `.env` files and secrets (rotate them immediately if it happens).
- Giant commits that mix unrelated changes (impossible to review or revert).
- `git pull` when `fetch` + inspect would avoid surprise merges.
- Not stashing before switching branches, then losing work to a checkout error.

## Quick revision summary

- Three areas: working tree -> index (staged) -> HEAD (committed).
- Branching: GitHub Flow (simple) vs Git Flow (releases) vs trunk-based (CI/CD).
- merge preserves history; rebase linearizes it; never rebase shared branches.
- Undo pushed work with `revert`; `pull = fetch + merge`.
- Atomic commits, imperative messages, `.gitignore` for secrets.

## Tips and Edge Cases

- Write atomic commits with imperative messages ("Fix login redirect", not "fixed stuff").
- Use `.gitignore` for secrets and build artifacts; never commit `.env` files.
- If you accidentally commit a secret: rotate it immediately and rewrite history only if the branch is private.
- Always pull/rebase before pushing to avoid merge conflicts with teammates.
- Git habits show up in your portfolio review — see [portfolio tips](../resume_interview/portfolio_tips.md).

## Further Reading

- [Git Documentation - git-scm](https://git-scm.com/doc) - Official book and references.
- [Git Tutorials - Atlassian](https://www.atlassian.com/git/tutorials) - Merge vs rebase explained clearly.
- [GitHub Flow - Docs](https://docs.github.com/en/get-started/using-github/github-flow) - The simple branching model.
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) - Commit message convention used at scale.

## Related Topics

- [ci_cd.md](../cloud_devops/ci_cd.md)
- [deploying_projects.md](../projects/deploying_projects.md)
- [project_architecture.md](../projects/project_architecture.md)
- [portfolio_tips.md](../resume_interview/portfolio_tips.md)

*Generated by job-prep-cli on 2026-08-05.*
