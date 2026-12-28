# Technology icons

The skill and project badges load SVGs from the [Iconify API](https://iconify.design/docs/api/svg.html) when the browser opens the page. Brand icons use the Devicon set and generic icons use Lucide.

`SKILL_ICONS` in `app.py` maps technology names to Iconify paths such as `devicon/python` or `lucide/database`. Add a mapping there for a new technology. The shared `technology_badge` Jinja macro renders the image and label. Unmapped technologies still render as text.

The icons require an internet connection and access to `api.iconify.design`. The browser sends image requests directly to that service, with the referrer suppressed.
