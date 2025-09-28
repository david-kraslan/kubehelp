# packages
import typer
from rich.console import Console
import subprocess

from kubehelp.logs import preprocess_logs, chunk_logs, extract_resources
from kubehelp.ollama_client import summarize_logs

app = typer.Typer(help="kubehelp: Summarize Kubernetes logs with AI (Ollama + Mistral).")
console = Console()

@app.command(help="Summarize logs from a file or Kubernetes pod using AI.")
def logs(
    file: str = typer.Option(None, "--file", "-f", help="Log file to analyze"),
    pod: str = typer.Option(None, "--pod", "-p", help="Kubernetes pod name to fetch logs from")
):
    """
    Summarize logs from a file or Kubernetes pod using AI.
    """

    if not file and not pod:
        console.print("[red]❌ Please provide --file or --pod[/red]")
        raise typer.Exit(1)

    # read logs
    if file:
        try:
            with open(file) as f:
                raw_logs = f.read()
        except FileNotFoundError:
            console.print(f"[red]❌ File not found: {file}[/red]")
            raise typer.Exit(1)
    elif pod:
        try:
            raw_logs = subprocess.check_output(["kubectl", "logs", pod]).decode()
        except subprocess.CalledProcessError as e:
            console.print(f"[red]❌ Failed to fetch logs for pod {pod}[/red]")
            console.print(e.output.decode())
            raise typer.Exit(1)

    # preprocess logs
    processed_logs = preprocess_logs(raw_logs)

    if not processed_logs.strip():
        console.print("[yellow]⚠️ No relevant logs found (only INFO/debug lines were removed).[/yellow]")
        raise typer.Exit(0)

    # extract resources (pods, DBs, services, images)
    resources = extract_resources(processed_logs)

    # add the pod name explicitly
    if pod:
        resources["pods"] = resources.get("pods", []) + [pod]

    # chunk logs for AI summarization
    chunks = chunk_logs(processed_logs, max_lines=500)

    console.print("[blue]🤖 Summarizing logs (it may take couple of seconds)...[/blue]")

    # summarize each chunk and combine
    full_summary = ""
    for chunk in chunks:
        summary = summarize_logs(chunk, resources=resources)
        full_summary += summary.strip() + "\n"

    console.print("[green]=== AI Summary ===[/green]")
    console.print(full_summary)


if __name__ == "__main__":
    app()
