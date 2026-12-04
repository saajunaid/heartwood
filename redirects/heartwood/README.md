# Forwarding page for the old demo address

The repo was renamed from `heartwood` to `rigid`, which moved the demo from
`saajunaid.github.io/heartwood/` to `saajunaid.github.io/rigid/`. GitHub does not
forward Pages sites after a rename, so old links would show a 404.

To keep old links working (including `?beta` survey links):

1. Create a new **public** repo named `heartwood` under `saajunaid`.
2. Upload this folder's `index.html` to its root (Add file → Upload files → Commit).
3. Settings → Pages → Deploy from a branch → `main` / `/ (root)` → Save.

After a minute, `saajunaid.github.io/heartwood/?beta` lands on `saajunaid.github.io/rigid/?beta`.
