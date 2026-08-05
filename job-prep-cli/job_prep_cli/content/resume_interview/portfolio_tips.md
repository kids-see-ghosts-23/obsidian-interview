# Portfolio Tips

At 15-20 LPA levels, interviewers verify your claims - they open your GitHub, click your demo links, and read your READMEs. A strong portfolio makes the difference between "says he built it" and "has built it". Think of it as your open-source storefront: a passerby should understand what you built, why it matters, and see it working in under two minutes.

## GitHub profile that passes inspection

- A clean profile picture, real name, and a one-line bio.
- 3-5 pinned repositories that are your best work - not tutorials.
- **README per project**: problem statement, architecture diagram, tech stack, setup instructions, screenshots/GIFs, live demo link, and "design decisions" section.
- Commit history: regular, atomic commits with meaningful messages; green history signals consistency.
- No large junk commits (node_modules, .env, secrets) - use .gitignore.

The README is the highest-leverage file in your repo. A strong README answers in order: what does it do (one paragraph + screenshot), how is it built (architecture diagram + stack), how do I run it, and why did you make these choices (design decisions). That last section gives interviewers ready-made questions you can ace — see [project architecture](../projects/project_architecture.md).

## The demo story

- Every portfolio project needs a live URL (see [deploying projects](../projects/deploying_projects.md)). A video walkthrough (2-3 min, screen recording with narration) works even better.
- Write a short demo script: what it does, the interesting part, how it is built.
- Include test coverage: a few unit/integration tests visible in the repo are worth more than a long feature list.

## Blogs and online presence

- Write 3-5 posts on what you built and what you learned (Medium, Dev.to, or your own site).
- Tutorial-style posts ("How I built X with a 60% faster search") double as proof of communication skills - product companies value this.
- LinkedIn: keep it consistent with the resume; share one update per project milestone.
- Contribute to open source (even small PRs) and mention them - maintainers' code reviews are strong social proof.

## What recruiters actually check

- Do the pinned projects match the resume?
- Are the demo links alive?
- Is the code organized, tested, and documented?
- Does the profile show consistency over time, or a burst before applications?

## Common Interview Questions

- Show me your best repository - walk me through it.
- Which contribution are you most proud of?
- How do you keep your portfolio updated?
- What did you learn from your open-source contribution?

## Common mistakes beginners make

- Pinning tutorial clones or copied projects.
- READMEs that are empty shells (no diagram, no demo, no setup).
- Committing `.env` files, `node_modules`, or generated junk.
- One massive "everything commit" instead of a coherent history.
- Demo links that 404 on interview day.

## Quick revision summary

- 3-5 pinned, real projects with READMEs (problem, architecture, setup, decisions).
- Live URLs + 2-minute demo video for every project.
- Regular atomic commits; tests visible; no junk in the repo.
- Blogs + open-source PRs as communication proof.

## Tips and Edge Cases

- Quality over quantity: 3 deep projects > 10 shallow forks.
- Every link on your resume must work on the day of the interview - check them.
- Never include code you do not understand - the design grill will expose it.
- Keep the portfolio evergreen: update as your skills grow; stale "2019-2021" profiles raise questions.
- The git habits recruiters check are covered in [git and version control](../version_control/git.md).

## Further Reading

- [Creating a Great README - GitHub Docs](https://docs.github.com/en/get-started/quickstart/creating-a-readme) - Structure that scales.
- [How to Create an Interactive Resume - GeeksforGeeks](https://www.geeksforgeeks.org/how-to-create-an-interactive-resume/) - Ideas for standing out.
- [GitHub Profile Best Practices](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile) - Official guidance.
- [Writing for Dev.to / Medium](https://dev.to/new) - Start publishing what you build.
