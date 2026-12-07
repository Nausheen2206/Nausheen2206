import base64
import html
import textwrap
from pathlib import Path


PROJECTS = [
    {
        "slug": "search-rescue-robot",
        "name": "Search & Rescue Robot",
        "description": [
            "AI-assisted robot detects survivors and hazards",
            "to support safer rescue operations.",
        ],
        "stack": ["Python", "Raspberry Pi", "YOLO11"],
        "accent": "#8B5CF6",
        "icon_asset": "assets/project-cards/icons/search-rescue-robot.png",
    },
    {
        "slug": "tale-treasury",
        "name": "Tale Treasury",
        "description": [
            "An interactive story world with branching tales,",
            "reader accounts, and collectible trophies.",
        ],
        "stack": ["React", "Node.js", "MongoDB"],
        "accent": "#8B5CF6",
        "icon_asset": "assets/project-cards/icons/tale-treasury.png",
    },
    {
        "slug": "ecg-arrhythmia-detection",
        "name": "ECG-Based Arrhythmia Detection",
        "description": [
            "Deep-learning experiments comparing single-lead and",
            "12-lead ECG classification on PTB-XL.",
        ],
        "stack": ["Deep Learning", "ECG", "PTB-XL"],
        "accent": "#8B5CF6",
        "icon_asset": "assets/project-cards/icons/ecg-arrhythmia-detection.png",
    },
    {
        "slug": "omniroute",
        "name": "OmniRoute",
        "description": [
            "Event-driven order fulfillment and fleet routing",
            "with Saga orchestration.",
        ],
        "stack": ["Java", "Kafka", "Spring Boot"],
        "accent": "#8B5CF6",
        "icon_asset": "assets/project-cards/icons/omniroute.png",
    },
    {
        "slug": "course-in-llms",
        "name": "Course-in-LLM-s",
        "description": [
            "Hands-on deep-learning coursework exploring the foundations",
            "behind large language models and modern AI systems.",
        ],
        "stack": ["Python", "Jupyter", "Deep Learning", "PyTorch"],
        "accent": "#A78BFA",
        "icon": """
            <circle cx="12" cy="7" r="3"/>
            <circle cx="5" cy="19" r="3"/>
            <circle cx="19" cy="19" r="3"/>
            <path d="M10.5 9.5 6.5 16.5M13.5 9.5l4 7M8 19h8"/>
        """,
    },
    {
        "slug": "enterprise-network-firewall",
        "name": "Enterprise Network Firewall",
        "description": [
            "Firewall simulation with protocol filtering, VLANs, ACLs,",
            "NAT, and core services for an enterprise network.",
        ],
        "stack": ["Python", "ACLs", "VLAN", "NAT"],
        "accent": "#22D3EE",
        "icon": """
            <path d="M12 3 21 7v5c0 5-3.8 8.2-9 10-5.2-1.8-9-5-9-10V7l9-4Z"/>
            <path d="m8.5 12 2.3 2.3 4.8-5"/>
        """,
    },
    {
        "slug": "code-plagiarism-detector",
        "name": "Code Plagiarism Detector",
        "description": [
            "Compares C++ source using rolling hashes, tries, and graph",
            "similarity to identify shared code patterns.",
        ],
        "stack": ["C++", "Rolling Hash", "Trie", "Graph Similarity"],
        "accent": "#F472B6",
        "icon": """
            <path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>
        """,
    },
    {
        "slug": "studyflow-ai",
        "name": "StudyFlow AI",
        "description": [
            "A student companion with an AI tutor, quiz generator,",
            "smart study planner, notes, and focus tools.",
        ],
        "stack": ["React", "Express", "MongoDB", "Gemini AI"],
        "accent": "#34D399",
        "icon": """
            <path d="m3 8 9-5 9 5-9 5-9-5Z"/>
            <path d="M6 10v6c3.5 3 8.5 3 12 0v-6M21 8v7"/>
            <circle cx="21" cy="17" r="1.5"/>
        """,
    },
    {
        "slug": "phishing-email-detection",
        "name": "Phishing Email Detection",
        "description": [
            "Email threat detection experiments using text processing,",
            "classical machine learning, and deep-learning models.",
        ],
        "stack": ["Python", "TensorFlow", "Scikit-learn", "NLP"],
        "accent": "#FB7185",
        "icon": """
            <rect x="3" y="5" width="18" height="14" rx="2"/>
            <path d="m4 7 8 6 8-6M16.5 16.5l2 2 3.5-4"/>
        """,
    },
]


def render_card(project, index):
    name = html.escape(project["name"])
    title = html.escape(project["name"])
    description = [html.escape(line) for line in project["description"]]
    accent = project["accent"]
    chips = []
    chip_x = 44
    chip_y = 292

    for label in project["stack"]:
        label = html.escape(label)
        chip_width = max(88, len(label) * 10 + 42)
        if chip_x + chip_width > 916:
            chip_x = 44
            chip_y += 42
        chips.append(
            f'<g><rect x="{chip_x}" y="{chip_y}" width="{chip_width}" height="34" rx="17" fill="#FFFFFF" fill-opacity=".72" stroke="{accent}" stroke-opacity=".24"/>'
            f'<circle cx="{chip_x + 17}" cy="{chip_y + 17}" r="4" fill="{accent}"/>'
            f'<text x="{chip_x + 30}" y="{chip_y + 23}" class="tag">{label}</text></g>'
        )
        chip_x += chip_width + 8

    if "icon_asset" in project:
        icon_path = Path(__file__).resolve().parent.parent / project["icon_asset"]
        icon_data = base64.b64encode(icon_path.read_bytes()).decode("ascii")
        icon_markup = (
            f'<image href="data:image/png;base64,{icon_data}" '
            'x="44" y="40" width="88" height="88" preserveAspectRatio="xMidYMid meet"/>'
        )
    else:
        icon = textwrap.dedent(project["icon"]).strip()
        icon_markup = (
            f'<rect x="44" y="40" width="88" height="88" rx="24" fill="{accent}" '
            f'fill-opacity=".14" stroke="{accent}" stroke-opacity=".3" stroke-width="2"/>'
            f'<g transform="translate(76 68) scale(2.3)" fill="none" stroke="{accent}" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="400" viewBox="0 0 960 400" role="img" aria-labelledby="title description">
  <title id="title">{title} project card</title>
  <desc id="description">{description[0]} {description[1]}</desc>
  <defs>
    <linearGradient id="surface" x1="0" y1="0" x2="960" y2="400" gradientUnits="userSpaceOnUse">
      <stop stop-color="#FFFCFF"/>
      <stop offset="1" stop-color="#E9DEFF"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="960" y2="400" gradientUnits="userSpaceOnUse">
      <stop stop-color="{accent}" stop-opacity=".78"/>
      <stop offset="1" stop-color="#C4B5FD" stop-opacity=".82"/>
    </linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#FFFFFF" stop-opacity=".9"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="card-clip">
      <rect x="3" y="3" width="954" height="394" rx="28"/>
    </clipPath>
    <style>
      .title {{ fill: #30234F; font: 700 42px 'Segoe UI', Arial, sans-serif; }}
      .copy {{ fill: #5E5672; font: 23px 'Segoe UI', Arial, sans-serif; }}
      .tag {{ fill: #46385F; font: 600 17px 'Segoe UI', Arial, sans-serif; }}
      .meta {{ fill: #7658B6; font: 600 15px 'Segoe UI', Arial, sans-serif; letter-spacing: 1.6px; }}
      .action {{ fill: {accent}; font: 700 17px 'Segoe UI', Arial, sans-serif; letter-spacing: 1px; }}
    </style>
  </defs>
  <rect x="3" y="3" width="954" height="394" rx="28" fill="url(#surface)" stroke="url(#edge)" stroke-width="3"/>
  <rect x="5" y="5" width="950" height="150" rx="26" fill="url(#sheen)" clip-path="url(#card-clip)"/>
  <path d="M32 6h896" stroke="#FFFFFF" stroke-opacity=".95" stroke-width="3" stroke-linecap="round"/>
  {icon_markup}
  <text x="160" y="62" class="meta">FEATURED PROJECT  /  {index:02d}</text>
  <text x="160" y="112" class="title">{name}</text>
  <text x="44" y="177" class="copy">{description[0]}</text>
  <text x="44" y="207" class="copy">{description[1]}</text>
  <path d="M44 237h872" stroke="#FFFFFF" stroke-opacity=".9" stroke-width="2"/>
  <text x="44" y="270" class="meta">TECH STACK</text>
  {"".join(chips)}
  <path d="M44 350h872" stroke="#FFFFFF" stroke-opacity=".9" stroke-width="2"/>
  <text x="44" y="381" class="action">OPEN REPOSITORY</text>
  <path d="M230 375h30m-9-9 9 9-9 9" fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""


def generate_project_cards(output_dir="assets/project-cards"):
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)

    for index, project in enumerate(PROJECTS, start=1):
        output_file = directory / f'{project["slug"]}.svg'
        output_file.write_text(render_card(project, index), encoding="utf-8")
        print(f"Project card created: {output_file}")


if __name__ == "__main__":
    generate_project_cards()
