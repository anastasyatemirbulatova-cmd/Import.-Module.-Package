from rich import print as rprint
from datetime import date

if __name__ == '__main__':
    today = date.today()
    rprint(f"[green]Текущая дата:[/green] {today}")
    rprint("[bold blue]Привет из программы 'Бухгалтерия'![/bold blue]")
