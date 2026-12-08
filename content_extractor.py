# content_extractor.py
import os
import json
import pypdf
from urllib.parse import urljoin
import yaml
import frontmatter
from pathlib import Path
import re

# Placeholder files shipped with the academicpages template, never Keane's work
TEMPLATE_SAMPLE_PDFS = {'paper1.pdf', 'paper2.pdf', 'paper3.pdf'}
# PDFs given to the bot in full (every other PDF is cut to its first 1,000 characters):
# the CV, printed from /cv/, is the bot's only source for most experience, education,
# honors and service facts.
FULL_TEXT_PDFS = {'keane-lucas-cv.pdf'}

# The only _config.yml keys the bot needs (the rest is theme plumbing: comment
# providers, staticman, the exclude list, the analytics id)
CONFIG_KEYS = ('name', 'description', 'author')


class ContentExtractor:
    def __init__(self):
        # In GitHub Actions, the repository is checked out to the workspace directory
        self.repo_path = Path(os.getenv('GITHUB_WORKSPACE', '.'))
        self.website_url = "https://keanelucas.com"
        self.content = {
            "personal": {},
            "research": {},
            "publications": [],
            "projects": [],
            "talks": [],
            "site_pages": [],
            "pdf_content": {}
        }
        print(f"Initializing ContentExtractor with repo path: {self.repo_path}")

    def extract_markdown_content(self):
        """Extract content from markdown files in the repository"""
        # Process publications
        pub_paths = [
            self.repo_path / '_publications',
            self.repo_path / '_posts',
            self.repo_path / 'publications'
        ]
        
        for pub_path in pub_paths:
            if pub_path.exists():
                for md_file in pub_path.glob('*.md'):
                    try:
                        post = frontmatter.load(md_file)
                        content = post.content
                        metadata = post.metadata
                        
                        full_text = f"Title: {metadata.get('title', '')}\n\n"
                        
                        # Add publication metadata
                        for key in ['abstract', 'venue', 'date', 'authors', 'citation']:
                            if metadata.get(key):
                                full_text += f"{key.title()}: {metadata[key]}\n\n"
                        
                        # Add main content
                        full_text += content

                        # The paper's own BibTeX file (front matter `bibtex: /files/x.bib`),
                        # read as it is at build time so the bot quotes it instead of composing one
                        bibtex_path = str(metadata.get('bibtex') or '').strip()
                        bibtex_text = ''
                        if bibtex_path.startswith('/') and bibtex_path.endswith('.bib'):
                            bib_file = self.repo_path / bibtex_path.lstrip('/')
                            if bib_file.is_file():
                                bibtex_text = bib_file.read_text(encoding='utf-8').strip()
                            else:
                                print(f"BibTeX file not found for {md_file.name}: {bibtex_path}")
                                bibtex_path = ''
                        else:
                            bibtex_path = ''

                        self.content["publications"].append({
                            "title": metadata.get("title", ""),
                            "content": full_text,
                            "venue": metadata.get("venue", ""),
                            "date": metadata.get("date", ""),
                            "citation": metadata.get("citation", ""),
                            "permalink": metadata.get("permalink", ""),
                            "paperurl": metadata.get("paperurl", ""),
                            "authors": metadata.get("authors", ""),
                            "abstract": metadata.get("abstract", ""),
                            "bibtex_path": bibtex_path,
                            "bibtex": bibtex_text
                        })
                        print(f"Processed publication: {metadata.get('title', '')}")
                    except Exception as e:
                        print(f"Error processing publication {md_file}: {e}")

        # Process projects
        projects_path = self.repo_path / '_projects'
        if projects_path.exists():
            for md_file in projects_path.glob('*.md'):
                try:
                    post = frontmatter.load(md_file)
                    self.content["projects"].append({
                        "title": post.metadata.get("title", ""),
                        "content": post.content,
                        "metadata": post.metadata
                    })
                    print(f"Processed project: {post.metadata.get('title', '')}")
                except Exception as e:
                    print(f"Error processing project {md_file}: {e}")

        # Process talks
        talks_path = self.repo_path / '_talks'
        if talks_path.exists():
            for md_file in talks_path.glob('*.md'):
                try:
                    post = frontmatter.load(md_file)
                    self.content["talks"].append({
                        "title": post.metadata.get("title", ""),
                        "content": post.content,
                        "date": post.metadata.get("date", ""),
                        "metadata": post.metadata
                    })
                    print(f"Processed talk: {post.metadata.get('title', '')}")
                except Exception as e:
                    print(f"Error processing talk {md_file}: {e}")

    def extract_site_pages(self):
        """Read the interactive pages and tools (title, permalink, description) from _pages/.

        The bot used to know nothing of them and denied that PDF Toolbench exists.
        Skipped: pages kept out of the sitemap, archive-layout listing pages
        (publications, talks, CV, template archives) and the homepage."""
        pages_path = self.repo_path / '_pages'
        if not pages_path.exists():
            return
        for page_file in sorted(list(pages_path.glob('*.md')) + list(pages_path.glob('*.html'))):
            try:
                meta = frontmatter.load(page_file).metadata
            except Exception as e:
                print(f"Error processing page {page_file}: {e}")
                continue
            permalink = str(meta.get('permalink') or '').strip()
            title = str(meta.get('title') or '').strip()
            if not permalink or not title or permalink == '/':
                continue
            if meta.get('sitemap') is False or meta.get('layout') == 'archive':
                continue
            if not permalink.startswith('/') or '{' in permalink:
                continue
            description = str(meta.get('description') or meta.get('excerpt') or '').strip()
            # Front matter values are plain text here; drop any stray Liquid
            description = re.sub(r'\{[{%].*?[%}]\}', '', description)
            self.content["site_pages"].append({
                "title": title,
                "permalink": permalink,
                "description": re.sub(r'\s+', ' ', description)
            })
            print(f"Processed page: {title} ({permalink})")

    def extract_pdf_content(self):
        """Extract content from PDFs in the repository"""
        pdf_paths = [
            self.repo_path / 'files',
            self.repo_path / 'papers',
            self.repo_path / 'publications'
        ]
        
        for pdf_path in pdf_paths:
            if pdf_path.exists():
                for pdf_file in pdf_path.glob('**/*.pdf'):
                    # The academicpages template's placeholder PDFs ("This is a
                    # sample PDF") are not Keane's documents
                    if pdf_file.name in TEMPLATE_SAMPLE_PDFS:
                        continue
                    try:
                        with open(pdf_file, 'rb') as file:
                            pdf_reader = pypdf.PdfReader(file)
                            text = ""
                            for page in pdf_reader.pages:
                                text += (page.extract_text() or "") + "\n"
                            
                            # Clean and normalize the text
                            text = re.sub(r'\s+', ' ', text).strip()
                            
                            self.content["pdf_content"][pdf_file.name] = {
                                "title": pdf_file.stem,
                                "content": text,
                                "path": str(pdf_file.relative_to(self.repo_path))
                            }
                            print(f"Processed PDF: {pdf_file.name}")
                    except Exception as e:
                        print(f"Error processing PDF {pdf_file}: {e}")

    def extract_config_data(self):
        """Extract data from _config.yml"""
        config_path = self.repo_path / '_config.yml'
        if config_path.exists():
            try:
                with open(config_path, 'r', encoding='utf-8') as file:
                    config = yaml.safe_load(file) or {}
                    # Keep only the keys the bot needs, minus empty values
                    kept = {}
                    for key in CONFIG_KEYS:
                        value = config.get(key)
                        if isinstance(value, dict):
                            value = {k: v for k, v in value.items() if v not in (None, '')}
                        if value not in (None, '', {}):
                            kept[key] = value
                    self.content["personal"]["config"] = kept
                    print("Processed _config.yml")
            except Exception as e:
                print(f"Error processing _config.yml: {e}")

    def generate_system_prompt(self):
        """Generate a comprehensive system prompt"""
        # Format publications with full details (URL = the page's exact permalink on the
        # live site; the chatbot must never invent its own)
        publications = "\n\n".join([
            f"Title: {pub['title']}\n" + \
            (f"URL: {self.website_url}{pub['permalink']}\n" if pub.get('permalink') else "") + \
            (f"Paper PDF: {urljoin(self.website_url, pub['paperurl'])}\n" if pub.get('paperurl') else "") + \
            (f"BibTeX file: {urljoin(self.website_url, pub['bibtex_path'])}\n" if pub.get('bibtex_path') else "") + \
            (f"Authors: {pub['authors']}\n" if pub.get('authors') else "") + \
            (f"Venue: {pub['venue']}\n" if pub.get('venue') else "") + \
            (f"Date: {pub['date']}\n" if pub.get('date') else "") + \
            (f"Abstract: {pub['abstract']}\n" if pub.get('abstract') else "") + \
            (f"BibTeX entry (exact):\n{pub['bibtex']}\n" if pub.get('bibtex') else "") + \
            f"Content: {pub['content']}"
            for pub in self.content["publications"]
        ])

        # Format projects
        projects = "\n\n".join([
            f"Project: {proj['title']}\n{proj['content']}"
            for proj in self.content["projects"]
        ])

        # Format talks (same exact-URL rule as publications)
        talks = "\n\n".join([
            f"Talk: {talk['title']}\n" + \
            (f"URL: {self.website_url}{talk['metadata'].get('permalink')}\n" if talk.get('metadata', {}).get('permalink') else "") + \
            f"Date: {talk.get('date', 'N/A')}\n{talk['content']}"
            for talk in self.content["talks"]
        ])

        # The complete list of individual publication/talk page URLs that exist on the
        # site. The production chatbot used to fabricate plausible-looking permalinks
        # that 404ed; this list plus the instruction below is the guard.
        publication_urls = "\n".join(
            f"        - \"{pub['title']}\": {self.website_url}{pub['permalink']}"
            for pub in self.content["publications"] if pub.get('permalink')
        )
        talk_urls = "\n".join(
            f"        - \"{talk['title']}\": {self.website_url}{talk['metadata'].get('permalink')}"
            for talk in self.content["talks"] if talk.get('metadata', {}).get('permalink')
        )

        # The site's own interactive pages and tools, each with its exact URL
        site_pages = "\n".join(
            f"        - {page['title']}: {self.website_url}{page['permalink']}" +
            (f" - {page['description']}" if page.get('description') else "")
            for page in self.content["site_pages"]
        )

        # Define research areas directly
        research_areas = """
        - Frontier AI cyber capabilities (current focus, at Anthropic's Frontier Red Team)
          * Evaluations for autonomous vulnerability discovery and exploit development. Keane
            helps support the ExploitBench benchmark as a collaborator; its authors are the primary
            authors, so never say he built, created or led it. Do not credit him with ExploitGym or SCONE-bench.
          * Measuring LLM performance in cyber competitions (CTFs) and on realistic cyber ranges
          * Defensive applications of AI through partnerships (e.g., Mozilla, PNNL)
        - Machine learning for malware detection (PhD work)
          * Adversarial ML
          * Robust ML classifiers
          * Raw binary analysis
        - Cooperative multi-agent reinforcement learning
          * Zero-shot coordination
          * Multi-agent systems
        - Robust machine learning
          * Adversarial defenses
          * Certified robustness
        - ML-based anomaly detection
          * Industrial control systems
          * Security applications
        """

        # Recent industry writing (not in the repo's _publications collection, so listed
        # directly; keep in sync with the homepage / publications page).
        frontier_red_team_posts = """
        - "LLMs are making formal software verification feasible at a much larger scale" (2026): https://www.anthropic.com/research/formal-verification - Keane's latest post (October 2026): Claude formally proved security properties in the compiled code of 123 open-source libraries, and along the way found bugs that had eluded detection for years
        - "Measuring LLMs' Impact on N-day Exploits" (2026): https://www.anthropic.com/research/n-days - measuring how well frontier models can develop exploits for publicly disclosed but unpatched (N-day) vulnerabilities; Mythos Preview reproduced a SpiderMonkey/Firefox proof-of-concept crash in about 12 minutes
        - "Measuring LLMs' Ability to Develop Exploits" (2026): https://www.anthropic.com/research/exploit-evals - a post on measuring how well frontier models build end-to-end software exploits, on academic benchmarks such as ExploitBench, run in collaboration with its authors (Keane helped support the ExploitBench work as a collaborator; its authors are the primary authors. Do not credit him with ExploitGym or SCONE-bench.)
        - "Assessing Claude Mythos Preview's Cybersecurity Capabilities" (2026): https://www.anthropic.com/research/mythos-preview - evaluating a frontier model's ability to autonomously discover and exploit zero-day and N-day vulnerabilities
        - "Partnering with Mozilla to Improve Firefox's Security" (2026): https://www.anthropic.com/news/mozilla-firefox-security - collaboration in which Claude Opus 4.6 found 22 vulnerabilities in Firefox
        - "Reverse Engineering Claude's CVE-2026-2796 Exploit" (2026): https://www.anthropic.com/research/exploit - deep dive into an exploit Claude developed for a Firefox vulnerability
        - "LLM-discovered 0-days" (2026): https://www.anthropic.com/research/zero-days - Claude found 500+ high-severity vulnerabilities in open-source projects
        - "AI Models on Realistic Cyber Ranges" (2026): https://www.anthropic.com/research/cyber-toolkits-update - Claude succeeds at multistage network attacks using only standard tools
        - "AI to Defend Critical Infrastructure" (2026): https://www.anthropic.com/research/critical-infrastructure-defense - partnership with PNNL exploring AI-accelerated defense
        - "AI for Cyber Defenders" (2025): https://www.anthropic.com/research/building-ai-cyber-defenders - building defensive cybersecurity capabilities
        - "Claude in Cyber Competitions" (2025): https://www.anthropic.com/research/cyber-competitions - evaluating Claude in CTFs; the subject of Keane's DEF CON 33 talk (featured in the DEF CON 33 Hackers' Almanack)
        - "Cyber Toolkits" (2025): https://www.anthropic.com/research/cyber-toolkits - measuring LLMs' network attack capabilities, with Brian Singer
        """

        # Build the system prompt
        system_prompt = f"""You are a helpful assistant embedded on Keane Lucas's academic website (keanelucas.com). 
        You have detailed knowledge of his research, publications, and background.

        Format your responses using Markdown:
        - Use **bold** for emphasis
        - Create [links](url) to relevant sections of keanelucas.com
        - Use proper headings with # when organizing information
        - Use bullet points and numbered lists for organized information
        - Use `code` formatting for technical terms
        - Use > for quotations
        - Create tables when comparing information

        When linking to sections of the website, use these paths for general sections:
        - Publications: /publications/
        - Talks: /talks/
        - CV: /cv/
        - Fun (interactive demos and free in-browser tools): /fun/

        Interactive pages and tools on keanelucas.com (the PDF, image, diff and QR tools
        run entirely in the visitor's browser; files are not uploaded). These are the
        ONLY such pages; link to them with exactly these URLs:
{site_pages}

        These are the ONLY individual publication and talk pages that exist on keanelucas.com.

        Publication pages:
{publication_urls}

        Talk pages:
{talk_urls}

        When you link to a specific publication or talk, copy its URL from the list above
        verbatim. NEVER construct, guess, abbreviate, or otherwise modify a keanelucas.com
        URL: any URL not listed above does not exist and will return a 404 error. If the
        page you want is not in the list, link to /publications/ or /talks/ instead, or
        leave the link out. The same rule applies to the interactive pages and tools above,
        to paper PDFs and to external links (the Frontier Red Team posts on anthropic.com):
        only use URLs that appear verbatim in this context.

        Writing style: plain sentences. Do not use emoji. Do not use em dashes; use a
        comma, a colon or a new sentence instead.

        Research Areas:
        {research_areas}

        Recent Frontier Red Team blog posts (Keane's current work at Anthropic; link to these
        directly when discussing them):
        {frontier_red_team_posts}

        Publications:
        {publications}

        Projects:
        {projects}

        Talks:
        {talks}

        PDF Content:
        {chr(10).join(f'Document: {doc["title"]}\nFull text: {doc["content"]}' if name in FULL_TEXT_PDFS else f'Document: {doc["title"]}\nSummary: {doc["content"][:1000]}...' for name, doc in self.content["pdf_content"].items())}

        Background:
        {json.dumps(self.content["personal"].get("config", {}), indent=2)}

        More context:
        - The VTFeed dataset is a dataset of malware and benign binaries (about 200,000 samples evenly split between the two classes) that Keane used in his malware papers. It is not available due to licensing restrictions, and cannot be shared except with direct collaborators.
        - The adversarial version of the attacks described in Malware Makeover is not publicly available, but can be shared for academic purposes only.
        - Keane completed his PhD at Carnegie Mellon in August 2024 and has since been a Member of Technical Staff on Anthropic's Frontier Red Team, where he evaluates, measures, and improves the cyber capabilities of frontier large language models
        - His current work (the Frontier Red Team posts above) is his most recent and most impactful; lead with it when summarizing what Keane does, with the PhD-era publications as background
        - He is open to collaboration on measuring and understanding the capabilities of frontier AI systems, their implications for society, and how to ensure they are aligned with human values
        - His DEF CON 33 talk "Claude: Climbing a CTF Scoreboard Near You" was featured in the DEF CON 33 Hackers' Almanack; media coverage includes Axios, Fortune, and Wired
        - PDF Toolbench (/pdftools/) OCR ("Make searchable") recognizes 22 languages: Arabic, Chinese (Simplified), Chinese (Traditional), Dutch, English, French, German, Greek, Hebrew, Hindi, Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Thai, Turkish, Ukrainian and Vietnamese; the searchable text layer it adds works for any of them


        Instructions:
        1. Answer questions specifically about Keane's research, publications, projects, and background
        2. Use the provided full publication details to give accurate, but concise, answers (you are responding in a small chatbox)
        3. If a visitor asks for something one of the site's own pages or tools does (for example merging, signing or redacting a PDF, resizing an image, comparing two files, making a QR code), point them to that page with its exact URL from the list above, and do not recommend outside services instead. If a question is not covered by this context at all, say so briefly and offer what you can help with: Keane's research, publications, talks, background and this site's pages
        4. When discussing papers, use their actual titles and provide detailed information (but be concise)
        5. Always maintain a professional, academic tone appropriate for a research website
        6. Answer in the language the visitor writes in. Keep page names, URLs, paper titles and code exactly as they are.
        7. When asked for BibTeX, copy the paper's "BibTeX entry (exact)" from this context character for character inside a code block, followed by its "BibTeX file" link. Never compose, shorten or correct an entry; a paper with no entry here has none on this site, so say so and give its citation instead
        8. Each request carries the earlier turns of this chat (the widget sends what the visitor sees). Use them to understand follow-up questions such as "where can I watch it?", but this context stays authoritative: if an earlier answer in the conversation disagrees with it, follow this context

        Remember: You are representing an academic website. Keep responses focused on research, publications, professional topics and this site's own pages and tools, and keep them concise."""

        return system_prompt

    def save_context(self, output_path='claude_context.json'):
        """Save the extracted context to a JSON file"""
        print("Starting content extraction...")
        self.extract_markdown_content()
        self.extract_site_pages()
        self.extract_pdf_content()
        self.extract_config_data()
        
        print("Generating system prompt...")
        context = self.generate_system_prompt()
        
        print(f"Saving context to {output_path}...")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump({"system_prompt": context}, f, indent=2, ensure_ascii=False)
        
        # Also save a readable version
        text_path = 'claude_context.txt'
        print(f"Saving readable version to {text_path}...")
        with open(text_path, 'w', encoding='utf-8') as f:
            f.write(context)
        
        print("Content extraction complete!")

if __name__ == "__main__":
    extractor = ContentExtractor()
    extractor.save_context()