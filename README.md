# Elite Male Models – static site

Static copy of www.elitemalemodels.com (Wix), used as the base for the redesign.

- Every page of the live site is a `.html` file at the root, with the same URL slug (`/about`, `/madrid-vip-male-escorts`, …). `vercel.json` turns on clean URLs so the old addresses keep working.
- Photos are loaded from the Wix media CDN (`static.wixstatic.com`).
- Forms open the visitor's e-mail app (mailto) until a form service is connected.
- `tools/` holds the generator: `python3 tools/build.py .` rebuilds every page from `tools/models.py` and `tools/build.py`.
