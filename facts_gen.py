import json
import random
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

def load_facts():
    with open("facts.json", "r") as f:
        return json.load(f)

def random_fact(category=None):
    facts = load_facts()
    if category and category in facts:
        return random.choice(facts[category])
    else:
        category = random.choice(list(facts.keys()))
        return random.choice(facts[category])

def main():
    console.print(Text("✨ Fun Fact Generator ✨", style="bold magenta", justify="center"))
    facts = load_facts()
    categories = ", ".join(facts.keys())

    console.print(f"\n[bold cyan]Available categories:[/bold cyan] {categories}")
    choice = console.input("\n[green]Pick a category (or press Enter for random): [/green]").strip().lower()

    fact = random_fact(choice if choice else None)

    console.print(Panel(f"💡 {fact}", style="bold yellow", expand=False))

if __name__ == "__main__":
    main()
