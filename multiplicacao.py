from rich import print
from rich.panel import Panel
from rich.console import Console

console = Console()



def multiplicacao():
    console.print(Panel.fit("[bold magenta]Multiplicação[/bold magenta]", border_style="magenta"))
    n1 = float(console.input("[bold magenta]Digite o primeiro número:[/bold magenta] "))
    n2 = float(console.input("[bold magenta]Digite o segundo número:[/bold magenta] "))

    result = n1 * n2

    console.print(
        f"[bold magenta]O resultado da multiplicação é:[/bold magenta] [bold magenta]{result}[/bold magenta]"
    )

if __name__ == "__main__":
    multiplicacao()