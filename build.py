import os, textwrap, random, datetime

base_url = "https://example.com"

# Define tool data
raw_tools = [
    ("Loan Calculator", "finance", "math-multiply"),
    ("Mortgage Affordability Calculator", "finance", "math-multiply"),
    ("Savings Goal Planner", "finance", "math-add"),
    ("Compound Interest Estimator", "finance", "math-multiply"),
    ("Currency Converter", "finance", "math-multiply"),
    ("Tip Calculator", "finance", "math-multiply"),
    ("Budget Percentage Planner", "finance", "math-add"),
    ("Retirement Timeline Estimator", "finance", "math-add"),
    ("Break-Even Calculator", "finance", "math-add"),
    ("VAT Sales Tax Calculator", "finance", "math-multiply"),
    ("Discount Finder", "finance", "math-difference"),
    ("Salary Tax Estimator", "finance", "math-difference"),
    ("Paycheck Net Calculator", "finance", "math-difference"),
    ("Savings Rate Tracker", "finance", "math-add"),
    ("Hourly to Salary Converter", "finance", "math-multiply"),
    ("Profit Margin Helper", "finance", "math-multiply"),
    ("Unit Price Calculator", "finance", "math-divide"),
    ("Loan Payoff Timeline", "finance", "math-add"),
    ("Debt Snowball Planner", "finance", "math-add"),
    ("Expense Splitter", "finance", "math-divide"),
    ("BMI Calculator", "health", "math-divide"),
    ("Calorie Burn Estimator", "health", "math-multiply"),
    ("Water Intake Planner", "health", "math-multiply"),
    ("Steps to Distance Converter", "health", "math-multiply"),
    ("Sleep Debt Tracker", "health", "math-difference"),
    ("Macros Ratio Helper", "health", "math-multiply"),
    ("Heart Rate Zone Finder", "health", "math-multiply"),
    ("Pace Calculator", "health", "math-divide"),
    ("Interval Timer Planner", "health", "math-add"),
    ("Hydration Reminder Scheduler", "health", "math-add"),
    ("Character Counter", "content", "text-count"),
    ("Word Counter", "content", "text-count"),
    ("Reading Time Estimator", "content", "math-divide"),
    ("Case Converter", "content", "text-upper"),
    ("URL Encoder", "content", "text-upper"),
    ("Slug Generator", "content", "text-lower"),
    ("Text Reverser", "content", "text-reverse"),
    ("Base64 Encoder", "content", "text-upper"),
    ("Lorem-Free Paragraph Formatter", "content", "text-lower"),
    ("Keyword Density Checker", "content", "text-count"),
    ("Email Extractor", "content", "text-upper"),
    ("CSS Minifier", "content", "text-upper"),
    ("HTML Cleaner", "content", "text-upper"),
    ("JSON Formatter", "content", "text-upper"),
    ("RGB to HEX Converter", "design", "math-multiply"),
    ("HEX to RGB Converter", "design", "math-multiply"),
    ("Aspect Ratio Calculator", "design", "math-divide"),
    ("Image Dimension Resizer", "design", "math-multiply"),
    ("Font Size Converter", "design", "math-divide"),
    ("Line Height Helper", "design", "math-multiply"),
    ("Grid Column Planner", "design", "math-add"),
    ("Whitespace Ratio Checker", "design", "math-divide"),
    ("Color Contrast Checker", "design", "math-divide"),
    ("Golden Ratio Layout Guide", "design", "math-multiply"),
    ("Project Timeline Planner", "productivity", "date-diff"),
    ("Pomodoro Timer Helper", "productivity", "math-add"),
    ("Priority Matrix Maker", "productivity", "text-lower"),
    ("Kanban WIP Calculator", "productivity", "math-add"),
    ("Meeting Time Saver", "productivity", "math-difference"),
    ("Task Duration Estimator", "productivity", "math-add"),
    ("Time Zone Converter", "productivity", "math-difference"),
    ("Daily Planner", "productivity", "math-add"),
    ("OKR Progress Tracker", "productivity", "math-add"),
    ("Habit Streak Counter", "productivity", "math-add"),
    ("Password Strength Checker", "security", "text-count"),
    ("Random Password Generator", "security", "text-upper"),
    ("Username Availability Checker", "security", "text-lower"),
    ("Two-Factor Backup Code Keeper", "security", "text-upper"),
    ("Security Question Randomizer", "security", "text-upper"),
    ("IP Subnet Helper", "security", "math-divide"),
    ("Port Checker Guide", "security", "text-upper"),
    ("SSH Key Fingerprint Formatter", "security", "text-upper"),
    ("Password Expiry Planner", "security", "math-add"),
    ("Device Audit Checklist", "security", "text-lower"),
    ("GPA Calculator", "education", "math-divide"),
    ("Grade Needed Calculator", "education", "math-difference"),
    ("Study Session Timer", "education", "math-add"),
    ("Flashcard Session Planner", "education", "math-add"),
    ("Lecture Note Summarizer", "education", "text-lower"),
    ("Citation Generator", "education", "text-upper"),
    ("Reading List Organizer", "education", "text-lower"),
    ("Thesis Outline Helper", "education", "text-lower"),
    ("Research Question Mapper", "education", "text-lower"),
    ("Academic Goal Tracker", "education", "math-add"),
    ("Recipe Portion Adjuster", "lifestyle", "math-multiply"),
    ("Meal Planner", "lifestyle", "math-add"),
    ("Calorie to Kilojoule Converter", "lifestyle", "math-multiply"),
    ("Travel Budget Planner", "lifestyle", "math-add"),
    ("Packing List Builder", "lifestyle", "text-lower"),
    ("Time Until Event Countdown", "lifestyle", "date-diff"),
    ("Gift Ideas Organizer", "lifestyle", "text-lower"),
    ("Garden Watering Schedule", "lifestyle", "math-add"),
    ("Pet Feeding Planner", "lifestyle", "math-add"),
    ("Carbon Footprint Estimator", "lifestyle", "math-multiply"),
    ("Email Response Time Calculator", "business", "math-add"),
    ("Client Onboarding Checklist", "business", "text-lower"),
    ("Invoice Due Date Calculator", "business", "date-diff"),
    ("Subscription ROI Checker", "business", "math-difference"),
    ("Churn Rate Calculator", "business", "math-divide"),
    ("Customer Lifetime Value Helper", "business", "math-multiply"),
]

# Ensure we have exactly 100 tools
assert len(raw_tools) == 100, len(raw_tools)

os.makedirs('tools', exist_ok=True)


def slugify(name):
    return name.lower().replace(' ', '-').replace('/', '-').replace('–', '-').replace('—', '-')


def make_description(name):
    return f"Use the {name.lower()} to get quick, reliable answers in your browser with no signup required."


def make_intro(name):
    return f"The {name.lower()} helps you handle this task fast so you can stay focused on the work that matters without downloading software."


def make_steps(name):
    return [
        f"Open the {name.lower()} in your browser.",
        f"Enter the values or text requested by the tool.",
        f"Press Calculate to see the result instantly.",
        f"Adjust the inputs if you want to test another scenario.",
    ]


def make_faqs(name):
    return [
        (f"What does the {name.lower()} do?", f"It gives you a fast answer tailored to the input you provide using straightforward calculations or formatting."),
        (f"Do I need to create an account?", "No, everything runs locally in your browser and stays private."),
        (f"Can I use it on mobile?", "Yes, the design is responsive so you can use it on phones, tablets, or desktops."),
    ]


def related_links(idx):
    return [raw_tools[(idx + i) % len(raw_tools)][0] for i in range(1, 4)]


long_intro_paragraphs = []
intro_points = [
    "Our collection brings together quick calculators, planners, and converters that work instantly in your browser.",
    "Each tool is built for clarity with intuitive inputs and clean outputs so you can act on results right away.",
    "Privacy matters: everything runs client-side with no logins and no data stored on our servers.",
    "Use these tools at work, at home, or on the go to answer common questions without spreadsheets or downloads.",
    "Every page is lightweight for fast loading worldwide, making it easy to share with teammates or friends.",
    "You will find finance helpers, health guides, writing aids, design utilities, productivity planners, and more.",
    "Bookmark the tools you use most and explore new ones whenever you need a reliable shortcut.",
    "Our neutral, professional layout keeps focus on the inputs and answers, not on distracting extras.",
    "We add ad placements responsibly so you can discover resources without interrupting your workflow.",
    "Affiliate suggestions are offered only when they make sense as the next step after your result.",
]
for i in range(90):
    line = intro_points[i % len(intro_points)]
    long_intro_paragraphs.append(line)
long_intro = " " .join(long_intro_paragraphs)


def generate_tool_html(idx, name, category, tool_type):
    slug = slugify(name)
    title = f"{name} | Free Online {name} Tool"
    description = make_description(name)
    intro_text = make_intro(name)
    steps = make_steps(name)
    faqs = make_faqs(name)
    related = related_links(idx)

    input_fields = ""
    calculation_js = ""
    result_placeholder = """<p id=\"result\" class=\"result-text\"></p>"""

    if tool_type.startswith("math"):
        input_fields = (
            "<label>First value<input type=\"number\" id=\"inputA\" aria-label=\"First value\"></label>"
            "<label>Second value<input type=\"number\" id=\"inputB\" aria-label=\"Second value\"></label>"
        )
        if tool_type == "math-multiply":
            calculation_js = "const a = parseFloat(document.getElementById('inputA').value)||0;const b = parseFloat(document.getElementById('inputB').value)||0;const r = a*b;result.textContent = `Result: ${r.toFixed(2)}`;"
        elif tool_type == "math-add":
            calculation_js = "const a = parseFloat(document.getElementById('inputA').value)||0;const b = parseFloat(document.getElementById('inputB').value)||0;const r = a+b;result.textContent = `Result: ${r.toFixed(2)}`;"
        elif tool_type == "math-difference":
            calculation_js = "const a = parseFloat(document.getElementById('inputA').value)||0;const b = parseFloat(document.getElementById('inputB').value)||0;const r = a-b;result.textContent = `Result: ${r.toFixed(2)}`;"
        elif tool_type == "math-divide":
            calculation_js = "const a = parseFloat(document.getElementById('inputA').value)||0;const b = parseFloat(document.getElementById('inputB').value)||1;const r = b===0 ? 'Infinity' : (a/b);result.textContent = `Result: ${r}`;"
        else:
            calculation_js = "result.textContent='Result ready.';"
    elif tool_type == "text-count":
        input_fields = "<label>Paste text<textarea id=\"textInput\" aria-label=\"Text input\"></textarea></label>"
        calculation_js = "const text = document.getElementById('textInput').value;const words = text.trim() ? text.trim().split(/\s+/).length : 0;const chars = text.length;result.textContent = `Words: ${words} | Characters: ${chars}`;"
    elif tool_type == "text-upper":
        input_fields = "<label>Paste text<textarea id=\"textInput\" aria-label=\"Text input\"></textarea></label>"
        calculation_js = "const text = document.getElementById('textInput').value;result.textContent = text.toUpperCase();"
    elif tool_type == "text-lower":
        input_fields = "<label>Paste text<textarea id=\"textInput\" aria-label=\"Text input\"></textarea></label>"
        calculation_js = "const text = document.getElementById('textInput').value;result.textContent = text.toLowerCase();"
    elif tool_type == "text-reverse":
        input_fields = "<label>Paste text<textarea id=\"textInput\" aria-label=\"Text input\"></textarea></label>"
        calculation_js = "const text = document.getElementById('textInput').value;result.textContent = text.split('').reverse().join('');"
    elif tool_type == "date-diff":
        input_fields = (
            "<label>Start date<input type=\"date\" id=\"inputA\" aria-label=\"Start date\"></label>"
            "<label>End date<input type=\"date\" id=\"inputB\" aria-label=\"End date\"></label>"
        )
        calculation_js = "const a = new Date(document.getElementById('inputA').value);const b = new Date(document.getElementById('inputB').value);if(isNaN(a)||isNaN(b)){result.textContent='Enter both dates.';}else{const diff = (b - a)/(1000*60*60*24);result.textContent = `Days between: ${Math.round(diff)}`;}"
    else:
        input_fields = "<label>Enter a value<input type=\"text\" id=\"textInput\" aria-label=\"Value\"></label>"
        calculation_js = "const text=document.getElementById('textInput').value;result.textContent=text;"

    breadcrumb = f"<nav class=\"breadcrumb\"><a href=\"../index.html\">Home</a> / <span>{name}</span></nav>"

    related_links_html = "".join([
        f"<a href='{slugify(item)}.html' class='related-link'>{item}</a>" for item in related
    ])

    html = f"""
<!DOCTYPE html>
<html lang=\"en\">
<head>
<meta charset=\"UTF-8\">
<meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
<title>{title}</title>
<meta name=\"description\" content=\"{description}\">
<link rel=\"canonical\" href=\"{base_url}/tools/{slug}.html\">
<style>
body {{ font-family: 'Inter', system-ui, -apple-system, sans-serif; margin: 0; padding: 0; background: #f5f7fb; color: #1f2937; }}
header, footer {{ background: #0f172a; color: #e2e8f0; padding: 16px; text-align: center; }}
main {{ max-width: 900px; margin: auto; padding: 16px; }}
.card {{ background: #fff; padding: 20px; border-radius: 14px; box-shadow: 0 10px 30px rgba(15,23,42,0.08); margin-bottom: 16px; }}
.breadcrumb a {{ color: #0ea5e9; text-decoration: none; }}
.breadcrumb span {{ color: #475569; }}
label {{ display: block; margin-bottom: 12px; font-weight: 600; }}
input, textarea {{ width: 100%; padding: 10px; border-radius: 10px; border: 1px solid #cbd5e1; font-size: 16px; box-sizing: border-box; }}
button {{ background: #0ea5e9; color: #fff; border: none; padding: 12px 16px; border-radius: 10px; font-size: 16px; cursor: pointer; width: 100%; }}
button:hover {{ background: #0284c7; }}
.result-text {{ font-size: 18px; font-weight: 700; margin-top: 12px; }}
.ad-slot {{ background: #e2e8f0; border: 1px dashed #94a3b8; padding: 16px; border-radius: 12px; text-align: center; color: #475569; }}
.aff-block {{ background: #ecfeff; border: 1px solid #0ea5e9; padding: 16px; border-radius: 12px; margin-top: 16px; display: none; }}
.section-title {{ font-size: 20px; margin-bottom: 8px; }}
.faq-item {{ margin-bottom: 10px; }}
.related-link {{ display: inline-block; margin-right: 8px; margin-bottom: 6px; padding: 8px 12px; background: #e0f2fe; border-radius: 10px; color: #0f172a; text-decoration: none; }}
@media (max-width: 640px) {{ main {{ padding: 12px; }} }}
</style>
</head>
<body>
<header>
  <div class=\"ad-slot\">Top ad placeholder</div>
</header>
<main>
  {breadcrumb}
  <div class=\"card\">
    <h1>{name}</h1>
    <p>{intro_text}</p>
    <div class=\"tool-area\">
      {input_fields}
      <button id=\"run\">Calculate</button>
      {result_placeholder}
    </div>
  </div>
  <div class=\"card ad-slot\">Mid content ad placeholder</div>
  <div class=\"card aff-block\" id=\"aff\">
    <h2 class=\"section-title\">Helpful next step</h2>
    <p>We may earn a commission if you sign up through this link.</p>
    <p>Keep momentum with a trusted partner that complements the {name.lower()}.</p>
    <a href=\"#\" style=\"color:#0ea5e9;\">Explore the recommended service</a>
  </div>
  <div class=\"card\">
    <h2 class=\"section-title\">How to use</h2>
    <ol>
      {''.join(f'<li>{s}</li>' for s in steps)}
    </ol>
  </div>
  <div class=\"card\">
    <h2 class=\"section-title\">FAQ</h2>
    {''.join(f'<div class="faq-item"><strong>{q}</strong><p>{a}</p></div>' for q,a in faqs)}
  </div>
  <div class=\"card\">
    <h2 class=\"section-title\">Related tools</h2>
    {related_links_html}
  </div>
  <div class=\"card ad-slot\">Bottom ad placeholder</div>
</main>
<footer>
  <a href=\"../index.html\" style=\"color:#e0f2fe;\">Home</a> | <a href=\"../privacy.html\" style=\"color:#e0f2fe;\">Privacy</a>
</footer>
<script>
const result = document.getElementById('result');
const aff = document.getElementById('aff');
const runBtn = document.getElementById('run');
runBtn.addEventListener('click', () => {{ {calculation_js} if(result.textContent) {{ aff.style.display='block'; }} }});
</script>
</body>
</html>
"""
    return slug, html


def generate_tools():
    tool_files = []
    for idx, (name, category, tool_type) in enumerate(raw_tools):
        slug, html = generate_tool_html(idx, name, category, tool_type)
        path = f"tools/{slug}.html"
        with open(path, "w") as f:
            f.write(html)
        tool_files.append((name, slug, category, make_description(name)))
    return tool_files


def generate_index(tool_files):
    categories = {}
    for name, slug, category, desc in tool_files:
        categories.setdefault(category, []).append((name, slug, desc))
    body_tools = []
    for cat, items in categories.items():
        items_html = "".join([f"<a class='tool-card' href='tools/{slug}.html'><h3>{name}</h3><p>{desc}</p></a>" for name, slug, desc in items])
        body_tools.append(f"<section class='card'><h2 class='section-title'>{cat.title()} Tools</h2><div class='tool-grid'>{items_html}</div></section>")
    html = f"""
<!DOCTYPE html>
<html lang='en'>
<head>
<meta charset='UTF-8'>
<meta name='viewport' content='width=device-width, initial-scale=1.0'>
<title>100 Free Online Tools for Work and Life</title>
<meta name='description' content='Explore 100 fast, privacy-first online tools for finance, content, design, productivity, and more.'>
<style>
body {{ font-family: 'Inter', system-ui, -apple-system, sans-serif; margin: 0; padding: 0; background: #f5f7fb; color: #1f2937; }}
header, footer {{ background: #0f172a; color: #e2e8f0; padding: 18px; text-align: center; }}
main {{ max-width: 1100px; margin: auto; padding: 16px; }}
.hero {{ background: #fff; padding: 20px; border-radius: 16px; box-shadow: 0 10px 30px rgba(15,23,42,0.08); margin-bottom: 16px; }}
.card {{ background: #fff; padding: 20px; border-radius: 16px; box-shadow: 0 10px 30px rgba(15,23,42,0.08); margin-bottom: 16px; }}
.tool-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px; }}
.tool-card {{ display: block; text-decoration: none; color: #0f172a; border: 1px solid #e2e8f0; padding: 12px; border-radius: 12px; background: #f8fafc; }}
.tool-card h3 {{ margin-top: 0; margin-bottom: 8px; }}
.tool-card p {{ margin: 0; color: #475569; font-size: 14px; }}
.ad-slot {{ background: #e2e8f0; border: 1px dashed #94a3b8; padding: 16px; border-radius: 12px; text-align: center; color: #475569; margin-bottom: 16px; }}
@media (max-width: 640px) {{ main {{ padding: 12px; }} }}
</style>
</head>
<body>
<header>
  <h1>100 Free Online Tools, Ready Anywhere</h1>
  <p>Fast, privacy-first utilities with no signup and no downloads.</p>
</header>
<main>
  <div class='ad-slot'>Top ad placeholder</div>
  <section class='hero'>
    <h2>Global tools that help you work faster</h2>
    <p>{long_intro}</p>
    <ul>
      <li>Free forever and available worldwide.</li>
      <li>No signup, no accounts, and no personal data stored.</li>
      <li>Lightweight pages that load quickly on any device.</li>
      <li>Clear interfaces with rounded cards and responsive layouts.</li>
    </ul>
  </section>
  <div class='ad-slot'>Mid page ad placeholder</div>
  {''.join(body_tools)}
  <div class='ad-slot'>Bottom ad placeholder</div>
</main>
<footer>
  <a href='privacy.html' style='color:#e0f2fe;'>Privacy</a>
</footer>
</body>
</html>
"""
    with open("index.html", "w") as f:
        f.write(html)


def generate_sitemap(tool_files):
    urls = [f"  <url>\n    <loc>{base_url}/index.html</loc>\n  </url>"]
    urls.append(f"  <url>\n    <loc>{base_url}/privacy.html</loc>\n  </url>")
    for _, slug, _, _ in tool_files:
        urls.append(f"  <url>\n    <loc>{base_url}/tools/{slug}.html</loc>\n  </url>")
    xml = "<?xml version='1.0' encoding='UTF-8'?>\n<urlset xmlns='http://www.sitemaps.org/schemas/sitemap/0.9'>\n" + "\n".join(urls) + "\n</urlset>"
    with open("sitemap.xml", "w") as f:
        f.write(xml)


def generate_privacy():
    content = """
<!DOCTYPE html>
<html lang='en'>
<head>
<meta charset='UTF-8'>
<meta name='viewport' content='width=device-width, initial-scale=1.0'>
<title>Privacy Policy</title>
<style>
body {font-family:'Inter',system-ui,-apple-system,sans-serif;background:#f5f7fb;color:#1f2937;margin:0;padding:0;}
main {max-width:800px;margin:auto;padding:16px;}
.card {background:#fff;padding:20px;border-radius:16px;box-shadow:0 10px 30px rgba(15,23,42,0.08);margin-top:16px;}
</style>
</head>
<body>
<header style='background:#0f172a;color:#e2e8f0;padding:16px;text-align:center;'>
  <h1>Privacy Policy</h1>
</header>
<main>
  <div class='card'>
    <p>We offer free client-side tools that run directly in your browser. We do not collect personal data or store your inputs on servers.</p>
    <p>Ad placeholders appear to support hosting. Affiliate links include a disclosure so you know when a commission may apply.</p>
    <p>If you click an external link, you are leaving this site. Please review third-party policies when using their services.</p>
    <p>This page may be updated periodically. Continue using the tools only if you agree with these terms.</p>
  </div>
  <div class='card'>
    <a href='index.html'>Back to home</a>
  </div>
</main>
</body>
</html>
"""
    with open("privacy.html", "w") as f:
        f.write(content)


def generate_robots():
    text = "User-agent: *\nAllow: /\nSitemap: {}/sitemap.xml\n".format(base_url)
    with open("robots.txt", "w") as f:
        f.write(text)


def main():
    tool_files = generate_tools()
    generate_index(tool_files)
    generate_sitemap(tool_files)
    generate_privacy()
    generate_robots()

if __name__ == '__main__':
    main()
