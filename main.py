from pathlib import Path
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")
client = genai.Client(http_options={"api_version": "v1beta"})

# 1. Read your local SKILL.md
skill_path = BASE_DIR / ".agent" / "skills" / "thesis-methodology-audit" / "SKILL.md"
skill_content = skill_path.read_text(encoding="utf-8")

# 2. Upload the thesis PDF
thesis_path = BASE_DIR / "sample_undergrad_thesis.pdf"
thesis_file = client.files.upload(file=str(thesis_path))

# 3. Call the Interactions API with "target" instead of "path"
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input=[
        {
            "type": "document",
            "uri": thesis_file.uri,
            "mime_type": thesis_file.mime_type,
        },
        {
            "type": "text",
            "text": "Audit the research methodology of this undergraduate thesis.",
        },
    ],
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agent/skills/thesis-methodology-audit/SKILL.md",
                "content": skill_content,
            }
        ],
    },
)

print(interaction.output_text)