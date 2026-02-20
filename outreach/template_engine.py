import random
from pathlib import Path
from config.settings import RESUME_LINK

UKUMI_URL = "Ukumi.ai"
MONTAGE_URL = "montage.app"


class TemplateEngine:
    def __init__(self):
        subjects_path = Path("data/subjects.txt")
        self.subjects = subjects_path.read_text().splitlines()
        random.shuffle(self.subjects)
        self.index = 0

    def generate_subject(self, company: str) -> str:
        if self.index >= len(self.subjects):
            random.shuffle(self.subjects)
            self.index = 0

        subject = self.subjects[self.index]
        self.index += 1

        return subject.format(company=company)

    def generate_body(self, name: str, company: str) -> str:
        """HTML body — used by Gmail."""
        return (
f"<html><body>"
f"<p>Dear {name},</p>"
f"<p>I'm Tanmay Sharma, an AI/ML Engineer from Pune. "
f"I joined {UKUMI_URL} early on and helped develop LangGraph podcast "
f"editing pipelines, Kafka real-time streaming, and microservices for GPU-accelerated "
f"video processing. The company got acquired by {MONTAGE_URL}, and I "
f"continued building a DSPy based engine for intelligent clip selection and a "
f"fault-tolerant Temporal.io orchestration system handling 100+ daily active users "
f"with a 65% retention rate.</p>"
f"<p>A year and a half in, I've learned something important: writing models isn't the "
f"job. The job is linking ML results to actual business metrics, identifying the right "
f"problems, handling noisy production data, and keeping systems running after the demo.</p>"
f"<p>My colleague articulated this better than I could:</p>"
f"<p>Timo Rößner (my CTO at Ukumi/Montage): \"He brings strong Python skills and a real "
f"knack for building scalable AI systems that hold up well beyond the prototype "
f"stage... Any team building AI-powered products at scale would benefit from having "
f"Tanmay on board.\"</p>"
f"<p>I believe what I've built aligns strongly with what {company} values—multi-agent "
f"systems, LLM pipelines, production infrastructure, and AI at scale. "
f"I'd love 15 minutes — I've included my <a href=\"{RESUME_LINK}\">resume</a>. "
f"Looking forward to hearing from you!</p>"
f"<p>Best,<br>Tanmay Sharma<br>"
f"<a href=\"https://linkedin.com/in/tanmay-sharma-2412-model-builder\">LinkedIn</a> · "
f"<a href=\"https://github.com/Tanmay-24\">GitHub</a></p>"
f"</body></html>"
        )

    def generate_body_plain(self, name: str, company: str) -> str:
        """Plain-text body — used by Outlook (Graph API sends as MIME plain)."""
        return (
f"Dear {name},\n\n"
f"I'm Tanmay Sharma, an AI/ML Engineer from Pune. "
f"I joined {UKUMI_URL} early on and helped develop LangGraph podcast "
f"editing pipelines, Kafka real-time streaming, and microservices for GPU-accelerated "
f"video processing. The company got acquired by {MONTAGE_URL}, and I "
f"continued building a DSPy based engine for intelligent clip selection and a "
f"fault-tolerant Temporal.io orchestration system handling 100+ daily active users "
f"with a 65% retention rate.\n\n"
f"A year and a half in, I've learned something important: writing models isn't the "
f"job. The job is linking ML results to actual business metrics, identifying the right "
f"problems, handling noisy production data, and keeping systems running after the demo.\n\n"
f"My colleague articulated this better than I could:\n\n"
f"Timo Roessner (my CTO at Ukumi/Montage): \"He brings strong Python skills and a real "
f"knack for building scalable AI systems that hold up well beyond the prototype "
f"stage... Any team building AI-powered products at scale would benefit from having "
f"Tanmay on board.\"\n\n"
f"I believe what I've built aligns strongly with what {company} values -- multi-agent "
f"systems, LLM pipelines, production infrastructure, and AI at scale. "
f"I'd love 15 minutes -- I've included my resume: {RESUME_LINK}\n"
f"Looking forward to hearing from you!\n\n"
f"Best,\n"
f"Tanmay Sharma\n"
f"LinkedIn: https://linkedin.com/in/tanmay-sharma-2412-model-builder\n"
f"GitHub: https://github.com/Tanmay-24"
        )
