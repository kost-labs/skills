# Deploying a flipbook to Vercel

Run these on the user's own computer, from a terminal agent or by hand, where the `vercel` and `gh` CLIs are signed in.
Cloud sessions and chat connectors usually can't create GitHub repos or Vercel projects, so hand the user these
steps, or run them yourself when you're in their terminal. Below, `SITE` is the folder the build script made and
`PROJECT` is its name.

## Before the first deploy

```bash
vercel whoami          # signed in? If not: vercel login (the user does this; it opens a browser)
gh auth status         # signed in to GitHub? If not: gh auth login
```

If either CLI is missing, ask before installing it (`npm i -g vercel`, `brew install gh`).
If the user belongs to more than one Vercel team, ask which one and add `--scope <team-slug>` to the vercel commands.

## Deploy

```bash
cd SITE
git init -b main
git add -A
git commit -m "Flipbook preview"
gh repo create PROJECT --private --source . --push   # private backup; skip if the user doesn't want a repo
vercel deploy --prod --yes                           # first run creates a Vercel project named after the folder
```

- `--yes` answers the setup questions with defaults, including the project name (the folder name). The CLI writes a
  `.vercel/` folder holding the project link; the build script's `.gitignore` keeps it out of git.
- This is a CLI deploy. The GitHub repo is a backup and history, not wired to Vercel. If the user also connects the repo
  in Vercel's dashboard, every push deploys too; then pick one way and stick to it.
- The production address is `https://PROJECT.vercel.app`. If the CLI reports a different one (the name was taken),
  rebuild with `--project <that-name>` or `--origin https://<that-address>` and the same `--guid`, then deploy again,
  or the preview card will point at the wrong host.

## Verify

```bash
URL="https://PROJECT.vercel.app"; GUID="<guid from the build output>"
curl -sI "$URL/$GUID/" | grep -iE '^HTTP|x-robots-tag|referrer-policy'   # 200, both headers
curl -s -o /dev/null -w '%{http_code}\n' "$URL/"                          # 404 (blank page)
curl -s -o /dev/null -w '%{http_code} %{content_type}\n' "$URL/$GUID/og.jpg"   # 200 image/jpeg
vercel project protection PROJECT                                         # shows what Vercel protects
```

Then open the link in a private browser window, signed out of Vercel. If it asks for a Vercel login, deployment
protection covers production for this account: tell the user, and ask before changing that setting, since turning it
off makes the link public to anyone who has it (which is the point, but it's their call).

Last, have the user send the link to themselves in Messages: the cover card should appear. Then try it on a phone held
upright (rotate prompt) and sideways (spreads).

## Update the book

Rebuild into the same folder with the same GUID, then commit and deploy:

```bash
python3 <skill>/scripts/build_flipbook.py --pdf new.pdf --title "..." --out SITE --guid <same guid> --force
cd SITE && git add -A && git commit -m "Update pages" && git push && vercel deploy --prod --yes
```

Old page images that no longer exist stay in the folder after `--force`; delete `SITE/<guid>/p/` before rebuilding
when the page count went down.

## Revoke a link

- New link, same project: delete `SITE/<old guid>/`, rebuild into SITE with no `--guid` (a new one is made) and
  `--force`, then commit and `vercel deploy --prod --yes`. The production address stops serving the old path. Vercel
  keeps each earlier deployment at its own unique `*.vercel.app` address; those weren't the shared link, but for a full
  revoke remove them too: `vercel list PROJECT`, then `vercel remove <deployment-url>`.
- Take it all down: `vercel remove PROJECT` (asks to confirm; removes the project and all its deployments) or delete
  the project in the Vercel dashboard. Deleting the GitHub repo is separate and permanent; do it only when the user
  asks.

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| No preview card in Messages | `og:image` not reachable (protection on, wrong host after a rename), or the image is cached from an earlier send |
| Pages blurry on iPad | `--long-side` too small; rebuild at 1600 |
| Page 1 on the left | Built with `--no-recto-start`, or the PDF's first page isn't the cover; check `--covers` |
| Back cover sits next to a page | The script pads with a blank so this shouldn't happen; check that `--back` or `--covers first-last` was used |
| Root shows a file list | You're on the local test server; Vercel serves the blank 404 instead |
| Vercel built a framework | A `package.json` ended up in SITE; keep the folder to the script's output only |
