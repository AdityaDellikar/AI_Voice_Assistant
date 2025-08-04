import speech_recognition as sr
from task_planner.planner import generate_task_plan, save_to_file
from rich.prompt import Prompt
from rich.console import Console

console = Console()


def get_voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        console.print("[bold cyan]🎤 Speak your goal...[/bold cyan]")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        console.print(f"[green]You said:[/green] [bold]{text}[/bold]")
        return text
    except sr.UnknownValueError:
        console.print("[red]🚫 Could not understand the audio.[/red]")
    except sr.RequestError as e:
        print(f"[red]🚨 API error:[/red] {e}")
    return None

if __name__ == "__main__":
    goal = get_voice_input()
    if goal:
        console.print("\n[bold magenta]🧠 Generating your task plan...[/bold magenta]")
        plan = generate_task_plan(goal)

        console.print("\n[bold blue]=== TASK PLAN ===[/bold blue]\n")
        console.print(plan)

        save = Prompt.ask("\n[bold yellow]💾 Do you want to save this task plan to a file?[/bold yellow] (yes/no)").strip().lower()
        if save in ["yes", "y"]:
            file_path = save_to_file(goal, plan)
            console.print(f"\n[bold green]✅ Saved to:[/bold green] [underline]{file_path}[/underline]")
        else:
            console.print("\n[red]❌ Not saved.[/red]")
