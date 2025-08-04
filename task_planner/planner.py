import ollama
from datetime import datetime
from rich.console import Console
from rich.prompt import Prompt

console = Console()

def generate_task_plan(goal):
    prompt = f"""
You are a smart assistant that helps break down complex goals into detailed, actionable steps.

Goal: "{goal}"

Provide a numbered task list to accomplish this goal.
For each task, include:
- Description
- Estimated time
- Tools or skills needed

Return in markdown format.
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response['message']['content']

def save_to_file(goal, content): 
    filename = goal.lower().replace(" ", "_") + "_" + datetime.now().strftime("%Y%m%d_%H%M%S")+ ".md"
    with open(filename, "w") as f:
        f.write(f"# Task Plan: {goal}\n\n")
        f.write(content)
    return filename

if __name__ == "__main__":
    user_goal = Prompt.ask("[bold blue]Enter your goal[/bold blue]")
    console.print("\n[bold green]Generating your task plan...[/bold green]")
    plan = generate_task_plan(user_goal)

    console.print("\n[bold magenta]=== TASK PLAN ===[/bold magenta]\n")
    console.print(plan)

    save = Prompt.ask("\n[bold yellow]Do you want to save this task plan to a file?[/bold yellow] (yes/no)").strip().lower()
    if save in ["yes", "y"]:
        file_path = save_to_file(user_goal, plan)
        console.print(f"\n[bold green]✅ Saved to:[/bold green] [underline]{file_path}[/underline]")
    else: 
        console.print("\n[red]❌ Not saved.[/red]")