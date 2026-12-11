# CLAUDE.md - FridayHacks Project Guide

## Company Knowledge Base

At the start of every session, before working on this project, read:

1. `~/Dev/swt/semakb/00-Index/Home.md` - company and project overview
2. `~/Dev/swt/semakb/00-Index/Media.md` - Media category context
3. `~/Dev/swt/semakb/02-Divisions/Media/fridayhacks/Overview.md` - FridayHacks context
4. `~/Dev/swt/semakb/02-Divisions/Media/fridayhacks/Architecture.md` - project architecture

Before making technical decisions, check `~/Dev/swt/semakb/03-Decisions/` for applicable ADRs. Record durable discoveries and decisions in the relevant Semakb notes when completing work.

Follow the shared repository and PR conventions in [AGENTS.md](AGENTS.md).

## Project Overview

FridayHacks is a technical blog documenting software engineering projects, experiments, and tutorials. The site is built with Jekyll and configured for Cloudflare Workers Static Assets at https://www.fridayhacks.com.

The blog started in 2015 and covers topics including:
- AI and machine learning projects
- Web development tutorials
- Developer tools and workflows
- Security and infrastructure
- Hackathon projects

## Technology Stack

- **Static Site Generator**: Jekyll 3.7
- **Theme**: HPSTR Jekyll Theme (customized)
- **Markdown**: Kramdown with GFM (GitHub Flavored Markdown)
- **Syntax Highlighting**: Rouge
- **CSS Preprocessor**: SCSS/Sass
- **Analytics**: Umami (privacy-friendly)
- **Hosting**: Cloudflare Workers Static Assets (production cutover pending)
- **Domain**: fridayhacks.com

## Project Structure

```
fridayhacks/
├── _config.yml          # Jekyll configuration
├── _data/
│   └── navigation.yml   # Navigation menu links
├── _includes/           # Reusable HTML partials
│   ├── head.html        # Meta tags, CSS, analytics
│   ├── navigation.html  # Site navigation
│   ├── footer.html      # Footer content
│   ├── scripts.html     # JavaScript includes
│   └── ...
├── _layouts/
│   ├── post.html        # Blog post layout
│   ├── page.html        # Static page layout
│   └── post-index.html  # Post listing layout
├── _posts/              # Blog posts (YYYY-MM-DD-slug.md)
├── _sass/               # SCSS stylesheets
├── _site/               # Generated site (do not edit)
├── assets/
│   ├── css/main.scss    # Main stylesheet
│   ├── fonts/           # Font Awesome fonts
│   ├── img/             # Images for posts
│   └── js/              # JavaScript files
├── about/               # About page
├── posts/               # Posts index page
├── tags/                # Tags index page
├── CHANGELOG.md         # Project changelog
├── Gemfile              # Ruby dependencies
├── Makefile             # Build commands
└── index.html           # Homepage
```

## Writing Blog Posts

### File Naming Convention

Posts must be placed in `_posts/` with the format:
```
YYYY-MM-DD-slug.md
```

Example: `2025-11-29-norai.md`

### Frontmatter Template

Every post must start with YAML frontmatter:

```yaml
---
layout: post
title: "Your Post Title Here"
description: "A brief description for SEO and social sharing."
tags: [tag1, tag2, tag3]
---
```

### Optional Frontmatter Fields

```yaml
---
layout: post
title: "Post with Feature Image"
description: "Description here"
tags: [example]
image:
  feature: feature-image.jpg    # Hero image (1600x800 recommended)
  thumb: thumb-image.jpg        # Thumbnail
  credit: Photographer Name     # Image credit
  creditlink: https://source.com
modified: 2025-01-15            # Last modified date
share: false                    # Disable social sharing
comments: false                 # Disable comments
---
```

### Content Guidelines

1. **Headings**: Start with `###` (h3) since the title is h1
2. **Images**: Store in `/assets/img/` or subdirectories like `/assets/img/projectname/`
3. **Image syntax**: `![Alt text](/assets/img/image.png)` or `![Alt text]({{ site.url }}/assets/img/image.png)`
4. **Code blocks**: Use triple backticks with language identifier
5. **Links**: Use standard markdown `[text](url)`
6. **Python commands**: Use `python3` when invoking the interpreter in examples, including `uv run python3` and `poetry run python3`. Preserve actual subcommand names such as `poetry python install`.

### Style Rules

- **Never use emojis or em dashes in blog posts**, including titles, descriptions, headings, and body text. Use regular hyphens or rewrite sentences instead of using em dashes.
- **No smart quotes** (use straight quotes)
- Keep descriptions concise (under 160 characters for SEO)
- Use active voice
- Include code examples where relevant
- Add diagrams using ASCII art in code blocks when helpful

### Example Post Structure

```markdown
---
layout: post
title: "Project Name: Brief Description"
description: "One sentence summary of the post."
tags: [technology, category, tool]
---

![Project Banner](/assets/img/project/banner.png)

### Introduction

Opening paragraph explaining the problem or motivation.

### Section Title

Content with code examples:

\`\`\`python
def example():
    return "Hello, World!"
\`\`\`

### Another Section

More content...

### Conclusion

Wrap-up and key takeaways.

---

*Optional footer note or credits*
```

## Development Commands

### Using Just

Requires Ruby, Bundler, and `just`.

```bash
just install    # Install Ruby dependencies
just check      # Build and verify discovery metadata (requires Python 3)
just run        # Serve at http://localhost:4000 with live reload
just help       # Show available commands (also the default for just)
```

### Using Make (Recommended)

```bash
make install    # Install Ruby dependencies
make run        # Serve site locally with live reload
make serve      # Alias for run
make build      # Build site for production
make clean      # Clean generated files
make help       # Show available commands
```

### Direct Jekyll Commands

```bash
bundle install                                    # Install dependencies
bundle exec jekyll serve --livereload            # Local development
bundle exec jekyll serve --host 0.0.0.0 --port 4000  # Accessible on network
bundle exec jekyll build                         # Production build
```

### Local Development URL

```
http://localhost:4000
```

## Adding Images

1. Create a subdirectory in `/assets/img/` for the project: `/assets/img/projectname/`
2. Add images with descriptive names: `homepage.png`, `diagram.png`
3. Optimize images before committing (compress PNGs, use appropriate formats)
4. Reference in posts: `![Description](/assets/img/projectname/image.png)`

Recommended image sizes:
- Feature images: 1600x800px
- Inline images: 800-1200px width
- Thumbnails: 400x400px

## Configuration

### Homepage Title Alignment

The homepage sets `header_align: left` in `index.html`. The post-index layout
applies the `header-title-left` class, styled in `_sass/_page.scss`, to align
the banner title beside the burger menu on desktop and mobile. The menu and
title form a left-aligned group centered vertically within the hero image,
with a 16px gap after the 48px button. The group has a 20px left inset on mobile
and a 25px left inset on desktop. The homepage navigation is rendered inside
the header row, with the icon and text vertically aligned beside each other.
The dropdown and animated submenu panels are positioned absolutely below the
button with their own responsive width and viewport-based height limit; they
must not inherit the button wrapper's 48px width or 45px height.
Its font size scales from 24px to 40px to fit beside the menu on narrow screens.
The FridayHacks hero title links to the homepage, including from paginated pages.

### Search Metadata and Discovery

`_includes/head.html` generates canonical URLs, escaped descriptions, social previews,
and JSON-LD via `structured-data.html`. Posts use `BlogPosting`; other pages use
`WebPage`. Set a concise `description` in frontmatter and use `modified` only for
actual content updates. Missing preview images fall back to `social_image`.

Jekyll generates `/sitemap.xml` and `/feed.xml`. `/robots.txt` permits crawling and
advertises the sitemap; `/llms.txt` generates a guide and index of published posts.
See the [discovery guide](docs/discovery.md) for structured data, build checks,
and production crawler verification.
Set `sitemap: false` to exclude an HTML page from the sitemap and mark it noindex.

### _config.yml Key Settings

```yaml
title: FridayHacks
url: https://www.fridayhacks.com
timezone: America/New_York
paginate: 5                    # Posts per page on homepage
permalink: /:categories/:title/

owner:
  name: FridayHacks
  email: contact@fridayhacks.com
  x: fridayhacks               # X/Twitter handle
```

### Adding Navigation Links

Edit `_data/navigation.yml`:

```yaml
- title: About
  url: /about/

- title: External Link
  url: https://example.com
```

## Deployment

Cloudflare Workers Builds publishes Jekyll output using `wrangler.jsonc` and
`src/worker.js`, matching Automators and Decentralizers. See
[deployment instructions](docs/deployment.md) for build settings, verification,
domain cutover, and rollback. GitHub Actions validates builds only. Legacy Grunt files are archived under
`tools/legacy-assets/` to keep Cloudflare from installing obsolete Node image
tools. Jekyll uses the committed assets and requires no Node dependencies.

## Git Workflow

### Branch Structure

- `master` - Main branch, deployed to production
- Feature branches for new posts or changes

### Commit Messages

For new posts:
```
add [post-slug] article
```

For updates:
```
update [description of change]
```

For fixes:
```
fix [description of fix]
```

### Required Documentation, Changelog, and Version Updates

For every change, including blog posts, code, configuration, and contributor rules, always update the relevant documentation, `CHANGELOG.md`, and `VERSION` before considering the work complete. Use semantic versioning (major for breaking changes, minor for new functionality, patch for fixes and documentation changes), and keep the changelog's release version consistent with `VERSION`.

For example, record a new post in `CHANGELOG.md`:

```markdown
## YYYY-MM-DD

### Added
- **Post Title** - Brief description of the post content and what it covers.
```

## Common Tasks

### Creating a New Post

1. Create file: `_posts/YYYY-MM-DD-slug.md`
2. Add frontmatter with title, description, tags
3. Write content following style guidelines
4. Add images to `/assets/img/slug/`
5. Test locally with `make run`
6. Update `CHANGELOG.md`
7. Leave changes ready for human review and commit

### Updating Site Configuration

1. Edit `_config.yml`
2. Restart Jekyll server (changes require restart)
3. Test locally before pushing

### Adding a New Page

1. Create directory: `/pagename/`
2. Create `index.md` with frontmatter:
   ```yaml
   ---
   layout: page
   title: "Page Title"
   ---
   ```
3. Add to navigation in `_data/navigation.yml` if needed

## Dependencies

### Ruby Gems (Gemfile)

- jekyll ~> 3.7
- jekyll-sitemap
- jekyll-feed
- jekyll-paginate
- jekyll-gist
- kramdown-parser-gfm
- webrick ~> 1.7

### External Resources

- Google Fonts (Lato)
- Font Awesome 6.5.1 (CDN)
- Umami Analytics

## Troubleshooting

### Common Issues

**Jekyll won't start**
```bash
bundle install
bundle exec jekyll serve
```

**Styles not updating**
```bash
make clean
make run
```

**Liquid template errors**
- Check frontmatter YAML syntax
- Ensure proper closing of Liquid tags
- Check for special characters in titles/descriptions

**Images not showing**
- Verify path starts with `/assets/img/`
- Check file exists and is committed
- Ensure filename matches exactly (case-sensitive)

## Code Style in Posts

### Supported Languages for Syntax Highlighting

Common languages: `bash`, `python`, `javascript`, `ruby`, `html`, `css`, `json`, `yaml`, `sql`, `go`, `rust`, `typescript`

### ASCII Diagrams

Use code blocks for architecture diagrams:

```
┌─────────────────┐    ┌─────────────────┐
│   Component A   │───▶│   Component B   │
└─────────────────┘    └─────────────────┘
```

Box-drawing characters: `─ │ ┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼ ▶ ▼`

## Contact

- Website: https://www.fridayhacks.com
- Email: contact@fridayhacks.com
- X/Twitter: @fridayhacks
