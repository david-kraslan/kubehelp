# packages
import subprocess

def summarize_logs(logs: str, resources: dict = None) -> str:
    """
    - summarize logs with Ollama + Mistral
    - inject detected resources (pods, services, databases, images) into prompt
    - produce concise, actionable summaries
    """

    resource_text = ""
    if resources:
        for k, v in resources.items():
            if v:
                resource_text += f"{k.capitalize()}: {v}\n"

    prompt = f"""
You are a Senior Kubernetes Engineer.
Summarize the root cause of these logs and suggest fixes.
Include exact resource names from the logs if available.
Keep it concise, actionable, and clear (max 5 bullet points).

{resource_text}

Logs:
{logs}
"""

    try:
        result = subprocess.run(
            ["ollama", "run", "mistral"],
            input=prompt.encode(),
            capture_output=True,
            check=True
        )
        return result.stdout.decode().strip()
    except subprocess.CalledProcessError as e:
        return f"❌ Failed to run Ollama: {e}"
