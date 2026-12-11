# Search and AI discovery

The homepage and its paginated pages show dated summaries and link to the full
articles. Each page uses its own canonical URL. The archive and tag pages
provide additional links to articles.

For each article, write a distinct description in frontmatter. The site uses it
for previews, search metadata, and the article guide. Add `modified` when you
actually revise the article so structured data reports a real modification date.

- `/sitemap.xml` lists canonical pages and posts. `/robots.txt` advertises it.
- `/feed.xml` provides the Atom feed.
- `/llms.txt` provides a Markdown guide with article URLs, publication dates,
  and descriptions. Published articles with `sitemap: false` are omitted. The
  guide supplements crawlable HTML and the sitemap.
- The homepage declares the `WebSite` identity in JSON-LD. Articles reference
  that identity and declare their title, author, URL, and publication date.

Run `just check` to build and validate canonical URLs, structured data, and guide
coverage against the sitemap. GitHub Actions runs the same validation.

After deployment, check that the production host serves these files and a
representative article. Submit the sitemap in Search Console and Bing Webmaster
Tools if those properties are configured. Verify that Cloudflare's bot controls
allow the search crawlers you want to reach, including OAI-SearchBot for ChatGPT
Search. Edge rules can block requests even when the site's robots file permits
crawling.

- [Google pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)
- [OpenAI crawler controls](https://developers.openai.com/api/docs/bots)
