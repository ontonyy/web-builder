# Web Builder

Eight reusable skills for planning a website, understanding an existing repository, and working through issues by topic. The [workflow guides](guides/README.md) include a new-site path, an existing-repository path, a GitHub milestone and issue walkthrough, and worked examples.

## Install into a website project

Use Python 3 and run the installer from this checkout.

### Try a small delivery task in Codex

Create a disposable visitor site, install the pack, and open Codex in the site directory.

```sh
demo_dir=$(mktemp -d)
python3 scripts/install-skills.py --host codex --project "$demo_dir"
cat > "$demo_dir/index.html" <<'HTML'
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Harbor Reading Room</title>
</head>
<body>
  <main>
    <h1>Harbor Reading Room</h1>
    <p>Open Saturday from 10:00 to 14:00.</p>
  </main>
</body>
</html>
HTML
cd "$demo_dir"
codex
```

Enter this prompt in Codex.

```text
$web-builder-deliver Read the installed delivery.md guide and add a link labeled "Email the reading room" inside the main content of index.html. Set its target to mailto:visits@example.org. Keep the existing heading and opening hours. Verify the link text and target, then report what you checked and the project-relative path to the delivery.md file you opened.
```

Check that the page has the email link and that Codex reports its verification and the installed guide at `.agents/skills/web-builder-deliver/references/delivery.md`.

### Install in an existing project

To install into a real project, pass its existing directory to `--project`. From this checkout, `python3 scripts/install-skills.py --host codex --project .` installs the pack here if `.agents/` is writable. If the workspace protects that directory, use a writable target project.

Choose `--host codex` or `--host claude` to install for one host. The installer places complete skill folders in the target project's `.agents/skills/` for Codex and `.claude/skills/` for Claude Code. An identical install is left in place. If an installed bundle differs, the installer lists the missing, modified, and unexpected files and any symbolic links. Review the paths and move the conflicting bundle outside the host's `skills/` directory before retrying. [Codex skill locations](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [Claude Code skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load)

If copying stops with an error, fix the cause and rerun the same command from the same Web Builder revision. The installer reuses completed bundles and copies the remaining ones.

Open a fresh session in the target project. In Codex, select the skill or use `$web-builder-project-planning`. In Claude Code, use `/web-builder-project-planning`. [Codex invocation](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills) · [Claude Code invocation](https://code.claude.com/docs/en/skills)

### Find `$web-builder-deliver` in Codex

Check for `.agents/skills/web-builder-deliver/SKILL.md` in the project where you want to use the skill. The installer copies the skill and its references into that project.

| What you see | Next step |
|---|---|
| The installer reports `Permission denied` or `Read-only file system` for `.agents/` | Choose an existing project with a writable skill directory, or use the disposable project above. Rerun the installer with that project as `--project`. |
| The skill file is missing | From the Web Builder checkout, run `python3 scripts/install-skills.py --host codex --project "/path/to/website"` with your target project's path. Then open Codex in that project. |
| The file exists and the skill is missing from `/skills` | Open a fresh Codex session in the target project. Use `/skills` or type `$` to select the skill. |
| Codex reports a skill context budget warning | The warning concerns the initial skill list Codex sends to the model. Select the skill explicitly with `$web-builder-deliver`. If you still need help loading it, give Codex the path to the installed `SKILL.md`. |

See [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) and the [Codex skill list and invocation guide](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills).

| Skill | Use it for |
|---|---|
| `web-builder-deliver` | Start or resume work, verify a scoped outcome, and capture knowledge by topic |
| `web-builder-project-planning` | Bootstrap, repository discovery, milestones and issues |
| `web-builder-design-content` | Journeys, content, design systems and accessibility |
| `web-builder-frontend-discovery` | UI behavior, routes, SEO, analytics and performance |
| `web-builder-architecture-backend-data` | Stack choices, boundaries, APIs and databases |
| `web-builder-identity-security-privacy` | Authentication, authorization, files and data handling |
| `web-builder-integrations-ai` | Providers, background jobs, payments, AI and evaluation |
| `web-builder-testing-delivery-operations` | Testing, release, observability and recovery |

Try “Help me plan an informational site with no repository yet” or “Review this repository and propose the next milestone using the current backlog.” Use `$web-builder-deliver` to resume from a checkpoint or capture evidence across several topics. For a focused request, invoke the topic skill that owns the outcome. The GitHub workflow prepares a draft before any requested tracker publication.

For evidence work across one or more repositories, use [topic analysis](guides/topic-analysis.md) to pin each checkout, capture approved evidence for a topic, and produce a private report and summary.

## Maintain the pack

Edit guidance in [guides/](guides/README.md). Entry points in `skills/` link to the installed copy of that guidance. Use the installer to assemble complete skill folders, each with its local `references/` directory. The installed copies remain usable if this checkout moves.

Use the [worked examples](guides/examples/README.md) to review both starting paths and a focused issue. See the [workflow validation record](validation/workflow-checks.json) for the walkthroughs completed so far.

Use the [builder pilot protocol and results template](validation/builder-pilot.md) to observe a README-first session on a real website task.

For each validation run, record the tested Web Builder commit or content fingerprint, the environment, the tool and host versions used, and the checks and results. Record which host checks exercised installation, discovery, or workflow invocation.
