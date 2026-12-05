# Backup runbook: Markdown export

The published posts and pages are backed up as Markdown in the
[practical-voyager-content](https://github.com/1leescott/practical-voyager-content) repo.

## Re-run the backup

```bash
git clone https://github.com/1leescott/practical-voyager-site.git
git clone https://github.com/1leescott/practical-voyager-content.git

python practical-voyager-site/scripts/export_wp_to_markdown.py \
  --site https://thepracticalvoyager.com \
  --out practical-voyager-content/content

cd practical-voyager-content
git diff --stat          # review what changed on the live site
git add -A && git commit -m "Refresh export from live site"
git push
```

## What the export covers

- Published posts and pages only (drafts, private and trashed items are not visible to the public API).
- Title, slug, URL, publish and modified dates, SEO title and meta description, and the body as Markdown.
- Not covered: images and media files, comments, plugin settings, MailPoet subscribers (none are stored here, and none should ever be committed), theme settings.

## When to run it

After every published post or page edit, and at least monthly. Because the diff shows exactly what changed, it doubles as a change log.

## Full-site backups

This Markdown export is a readable copy of the writing, not a full restore point. Full site backups (database and files) come from the hosting provider's backup tools.
