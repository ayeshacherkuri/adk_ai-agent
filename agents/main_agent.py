from agents.task_agent import task_agent
from agents.notes_agent import notes_agent
from agents.calendar_agent import calendar_agent

def main_agent(user_input):
    text = user_input.lower()

    if "task" in text:
        return task_agent(user_input)
    elif "meeting" in text or "schedule" in text:
        return calendar_agent(user_input)
    elif "note" in text:
        return notes_agent(user_input)
    else:
        return "I can help with tasks, notes, and scheduling."