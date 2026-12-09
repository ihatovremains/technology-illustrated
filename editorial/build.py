"""Build the issue index and latest feature from the issue catalogue."""
import json
from html import escape
from pathlib import Path
from string import Template

editorial = Path(__file__).resolve().parent
docs = editorial.parent / "docs"
issues = json.loads((editorial / "issues.json").read_text(encoding="utf-8"))
issues.sort(key=lambda issue: int(issue["number"]), reverse=True)
if len({int(issue["number"]) for issue in issues}) != len(issues):
    raise ValueError("Use a unique issue number for every spread.")

row_template = Template("""
        <li><a class="catalogue-row" href="$href">
          <span class="number">$number</span><img src="$thumbnail" alt="" width="76" height="47" loading="lazy">
          <span class="entry-title">$title</span><span class="entry-topic">$topic</span>
          <time datetime="$date">$display_date</time>
        </a></li>""")
rows = []
records = []
for issue in issues:
    href = f"issues/{issue['number']}/index.html"
    share_image = issue.get("share_image", issue["cover"])
    for filename in (href, issue["cover"], issue["thumbnail"], share_image):
        if not (docs / filename).is_file():
            raise FileNotFoundError(filename)
    record = {key: escape(value, quote=True) for key, value in issue.items()}
    record["href"] = escape(href, quote=True)
    record["share_image"] = escape(share_image, quote=True)
    record["share_alt"] = record.get("share_alt", record["title"])
    records.append(record)
    rows.append(row_template.substitute(record))

latest = records[0]
# The series link preview features the orange-peel issue independently of the homepage lead.
shared = next(record for record in records if record["number"] == "02")
template = Template((editorial / "home.html").read_text(encoding="utf-8"))
count = f"{len(records)} issue" + ("s" if len(records) != 1 else "")
(docs / "index.html").write_text(
    template.substitute(
        latest, rows="".join(rows), count=count, shared_number=shared["number"],
        shared_topic=shared["topic"], shared_intro=shared["intro"],
        share_image=shared["share_image"], share_alt=shared["share_alt"],
    ), encoding="utf-8"
)
