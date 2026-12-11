# FridayHacks contributor instructions

## Company Knowledge Base

At the start of every session, before working on this project, read:

0. `~/Dev/swt/semakb/README.md` - vault orientation
1. `~/Dev/swt/semakb/00-Index/Home.md` - company and project overview
2. `~/Dev/swt/semakb/00-Index/Media.md` - Media category context
3. `~/Dev/swt/semakb/02-Divisions/Media/fridayhacks/Overview.md` - FridayHacks context
4. `~/Dev/swt/semakb/02-Divisions/Media/fridayhacks/Architecture.md` - project architecture

Before making technical decisions, check `~/Dev/swt/semakb/03-Decisions/` for applicable ADRs. Record durable discoveries and decisions in the relevant Semakb notes when completing work.

## Project Guide

Read `CLAUDE.md` for project structure, writing conventions, development commands, and contribution guidance before making changes.

## Blog Post Style

Never use emojis or em dashes in blog posts, including titles, descriptions, headings, and body text. Use regular hyphens or rewrite sentences instead of using em dashes.

## Required Updates

For every change, including blog posts, code, configuration, and contributor rules, always update the relevant documentation, `CHANGELOG.md`, and `VERSION` before considering the work complete. Use semantic versioning (major for breaking changes, minor for new functionality, patch for fixes and documentation changes), and keep the changelog's release version consistent with `VERSION`.

## Semaharness conventions

- Keep the root README focused on getting started and linking to project documentation.
- Put detailed documentation in `docs/`, tests in `tests/`, and standalone scripts in `scripts/`.
- Update the [changelog](docs/changelog.md), [roadmap](docs/roadmap.md) when applicable, and [deployment guide](docs/deployment.md) when deployment changes.
- Leave commits to the human. Stage files only on explicit instruction.
- Avoid emojis and em dashes in generated text.
- Suggest a Conventional Commits PR title in the final response. Use `type(scope): short description` with `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `perf`, or `ci`.
- Include the following checklist in PR descriptions and address CodeRabbit comments before requesting human review.

```markdown
## Checklist

- [ ] PR is based on a development branch
- [ ] Don't send big changes all at once. Split up big PRs into multiple smaller PRs that are easier to manage and review
- [ ] Read the contribution guide, if such guide exists
- [ ] PR title follows Conventional Commits style
```
