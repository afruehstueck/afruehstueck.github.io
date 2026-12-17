# Anna Frühstück
my online portfolio - available [here](http://afruehstueck.github.io)

Powered by [Jekyll](https://jekyllrb.com/) and built on [sustain](https://github.com/jekyller/sustain)

Publications use the `year` in each paper's front matter. Within a year, papers
are ordered newest first by the commit that first added the Markdown file. Papers
added together are ordered by filename. No extra front matter is required.

Set **Settings → Pages → Build and deployment → Source** to **GitHub Actions**
so the Pages workflow can read the full Git history before building. For a local
preview with the same ordering, run `python3 _scripts/paper_creation.py` before
`bundle exec jekyll serve`. Rerun the script after committing new papers.

The home page's Research Coauthors list comes from `authors` in `_papers/` and
updates on every Jekyll build. Use a consistent spelling for repeat coauthors.
To link a name, add its exact spelling and website to `_data/coauthor_links.yml`.
Names without a URL appear as plain text.
