import json

def analyze_meeting_notes(notes: str) -> dict:
    """
    Mock AI function to extract action items from meeting notes.
    In a real scenario, this would call an LLM (e.g., via OpenAI API).
    """

    # Mocking a basic regex-like extraction for the prototype
    # A real LLM would understand context, assignments, and deadlines better.

    extracted_data = {
        "summary": "Meeting notes processed.",
        "tasks": []
    }

    lines = notes.split('\n')
    for line in lines:
        lower_line = line.lower()
        if "todo:" in lower_line or "action:" in lower_line:
            # Simple extraction: "TODO: Fix vulnerability by YYYY-MM-DD"
            parts = line.split(":")
            if len(parts) > 1:
                task_text = parts[1].strip()

                # Mock deadline extraction
                deadline = None
                if "by " in task_text:
                    subparts = task_text.split("by ")
                    if len(subparts) > 1:
                        deadline = subparts[1].strip()
                        task_text = subparts[0].strip()

                extracted_data["tasks"].append({
                    "title": task_text,
                    "deadline": deadline
                })

    if not extracted_data["tasks"]:
        extracted_data["summary"] = "No explicit tasks found. (Mock AI logic: try starting lines with 'TODO:')"

    return extracted_data

def generate_daily_briefing(tasks: list) -> str:
    """
    Mock AI function to generate a daily briefing from a list of tasks.
    """
    if not tasks:
        return "You have no outstanding tasks. Great job!"

    briefing = "Good morning! Here is your AI-summarized daily briefing:\n\n"

    todo_count = 0
    for task in tasks:
        if task.get("status") == "TODO":
            todo_count += 1
            project = task.get("project_name") or "General"
            deadline = f" (Due: {task.get('deadline')})" if task.get('deadline') else ""
            briefing += f"- [{project}] {task['title']}{deadline}\n"

    briefing += f"\nTotal pending tasks: {todo_count}"

    return briefing
