# CV Generation & Tailoring Guide

This workspace is set up as a **Markdown-First Master Portfolio Pipeline**. It lets you maintain a single source of truth for your career history and easily generate a beautifully styled PDF CV whenever you need it.

---

## Workspace Structure
*   [portfolio.md](portfolio.md) — The Master Portfolio. This is the source-of-truth markdown file containing all your experiences, summary, and skills.
*   [build.py](build.py) — The Python-based compilation script that parses the markdown and embeds it into the HTML layout.
*   [resume.css](resume.css) — The stylesheet containing layout, typography (Inter & Outfit), tech badge styles, and print-media directives.
*   [resume.html](resume.html) — The compiled HTML output, ready to be opened in any browser and saved as PDF.
*   [todo.md](todo.md) — A checklist for future portfolio updates and metrics additions.

---

## How to Compile the Resume
Whenever you modify [portfolio.md](portfolio.md) or [resume.css](resume.css), compile the output page by running:

```bash
python3 build.py
```

This will instantly refresh [resume.html](resume.html).

---

## How to Save as a PDF
1.  Open [resume.html](resume.html) in Chrome or Safari (e.g. run `open resume.html` from terminal).
2.  Press **Cmd + P** (Print).
3.  Apply these settings:
    *   **Destination:** `Save as PDF`
    *   **Background Graphics:** **Check/Enable** (required to render the background colors of the tech badges).
    *   **Headers and Footers:** **Uncheck/Disable** (removes the default browser date and file URL print header).
4.  Click **Save**.

---

## How to Tailor Your CV for Specific Roles

When applying to a new role, you should tailor the CV to match the keywords and focus of that job description. Here is the workflow:

### Step 1: Create a Role-Specific Portfolio File
Instead of overriding your master portfolio, duplicate it. For example, if you are applying for a **Tech Lead** role:
```bash
cp portfolio.md portfolio_tech_lead.md
```

### Step 2: Tailor the Content
Open `portfolio_tech_lead.md` and make targeted adjustments:
1.  **Professional Summary:** Rewrite the summary to highlight leadership, mentoring, and system design rather than just coding.
2.  **Core Competencies (Tech Stack):** Re-order your technical skills so the most relevant libraries or practices (e.g., CI/CD, Architecture, Testing) are at the top.
3.  **Experience Bullets:** Highlight leadership achievements. For example, emphasize that you performed code reviews, defined architecture, estimated Change Requests, and worked with Product Owners.

### Step 3: Compile the Target Portfolio
Open [build.py](build.py) and change the input path to point to your tailored file, or run a quick command line override if updating the script.
*(Tip: In `build.py`, change line 118 `portfolio_path = os.path.join(base_dir, 'portfolio.md')` to point to your tailored markdown file, e.g. `'portfolio_tech_lead.md'`)*

Then compile:
```bash
python3 build.py
```

---

## Customizing Aesthetics
You can easily adjust the theme color or fonts inside [resume.css](resume.css):
*   **Change Main Branding Color:** Edit the `--color-primary` CSS variable:
    ```css
    --color-primary: #0f766e; /* Change this hex code to any color (e.g. Navy: #1e3a8a) */
    ```
*   **Change Fonts:** The document uses Google Fonts. You can change the imports at the top of the file to load different fonts.
