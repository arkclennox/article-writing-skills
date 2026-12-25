# article-writing-skills

An agent skill that takes a blog article from keyword to scheduled post in seven ordered stages. Each stage leaves evidence in a file, and a gate script checks that evidence before the article may be published.

📖 Full guide: [English](https://www.arkclennox.com/claude-writing-skill-for-blog-articles.html) · [Bahasa Indonesia](https://www.arkclennox.com/id/menulis-artikel-dengan-ai.html)

It exists because agents skip steps when told to hurry. In a single before/after test with the same "be quick" request, the agent without this skill skipped the brief, the competitor analysis and the audit. With the skill it did all three, and kept the article as a draft because the cover image was missing.

> The skill's instructions and the script's messages are written in Indonesian. The workflow works for articles in any language.

## Stages

| # | Stage | Skills loaded | Evidence |
|---|---|---|---|
| 1 | Brief | `seo-content-brief` | `brief/NN-slug.md` |
| 2 | Draft | `antislop`, `antislop-copywriting` | `artikel/NN-slug.html` |
| 3 | Audit | `seo-content` | `## Audit` section in the brief |
| 4 | Edit | `unslop-seo` | its check script prints `0 hits` |
| 5 | Fact check | none | `## Cek fakta` table in the brief |
| 6 | Cover | `seo-blog-images`, `gflow-cli` | `artikel/gambar/slug.jpg` |
| 7 | Publish | `seo-schema`, only when needed | status in the content plan |

## Install

With the skills CLI:

```bash
npx skills add arkclennox/article-writing-skills -g
```

Or with git:

```bash
git clone https://github.com/arkclennox/article-writing-skills.git ~/.agents/skills/article-writing-skills
```

If your agent does not read `~/.agents/skills`, link the folder into its own skills directory. For Claude Code:

```bash
ln -s ~/.agents/skills/article-writing-skills ~/.claude/skills/article-writing-skills
```

Start a new session afterwards so the agent picks it up.

## Required skills

This skill coordinates other skills and does not bundle them. Install them separately:

| Skill | Source |
|---|---|
| `seo-content-brief`, `seo-content`, `seo-schema` | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) |
| `antislop`, `antislop-copywriting` | [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) |
| `unslop-seo`, `seo-blog-images` | [Illyism/seo-skills](https://github.com/Illyism/seo-skills) |
| `gflow-cli` | [ffroliva/gflow-cli](https://github.com/ffroliva/gflow-cli) (needs a Google account with Flow access) |
| `keyword-research` (when the plan has no search volumes) | [arkclennox/keyword-reseach-skills](https://github.com/arkclennox/keyword-reseach-skills) |

The gate script needs Python 3 and no extra packages. The cover commands use `sips`, which is macOS only; use any image tool on other systems.

## Usage

Ask your agent for an article, for example:

> Write the next article in the plan and schedule it.

The skill reads the project's content plan first (titles, keywords, schedule, publishing permission). Rules in that plan override the skill. Without permission to publish, the agent hands over a draft and asks.

## Gate script

```bash
python3 scripts/cek_artikel.py brief/01-slug.md artikel/01-slug.html artikel/gambar/slug.jpg
```

It prints `LOLOS` (passed) and exits 0, or lists each `GAGAL` (failed) item and exits 1. It checks that:

- the brief has every required section, at least three competitors, an audit score and source URLs
- every row of the fact-check table is resolved: `COCOK` (matches), `DIPERBAIKI` (corrected) or `DIBUANG` (removed)
- the title is at most 60 characters, the description at most 150, and the alt text 80-160
- the article has an H2, no H1, no em or en dashes and no unresolved fact markers
- the cover is 16:9, at least 1200 px wide and at most 350 KB

The script checks form, not truth: it reads the fact-check table but cannot tell whether the sources were really opened.

The link checker needs a connection. It prints `MATI` and exits 1 for pages that return 404 or 410 or have no working domain, and `PERIKSA` for anything it could not confirm:

```bash
python3 scripts/cek_tautan.py artikel/01-slug.html
```

## Files

- `SKILL.md`: the workflow
- `references/blogger.md`: how to install and schedule a post in Blogger's editor, with its known traps
- `scripts/cek_artikel.py`: the gate
- `scripts/cek_tautan.py`: the link checker

## License

[MIT](LICENSE). The required skills listed above have their own licenses.
