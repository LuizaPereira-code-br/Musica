import time
import os
from rich.console import Console
from rich.live import Live

console = Console()

def clear():
    os.system("cls" if os.name == "nt" else "clear")
    
clear()

def write(text, speed, cor="white"):
    linha = ""

    with Live("", console=console, refresh_per_second=20, transient=True) as live:
        for letra in text:
            linha += letra
            live.update(f"[{cor}]{linha}[/]")
            time.sleep(speed)
    
    console.print(f"[bold {cor}]{text}[/]")
    time.sleep(0.6)

def sing():
    clear()

    write("Ela é problemática e eu também", 0.06)
    time.sleep(0.5)
    write("E é por isso que nós dois juntos se dá muito bem", 0.05)
    time.sleep(0.8)
    write("Ela surta e eu também", 0.06)
    time.sleep(0.5)
    write("A raiva de nós dois juntos", 0.05)
    time.sleep(1.2)
    write("Faz criar um buraco em Setealém", 0.05)
    time.sleep(1.2)
    write("Ela fica linda com esse vestidinho preto",0.05)
    time.sleep(0.6)
    write("Esse tênis All Star", 0.05)
    time.sleep(0.4)
    write("Essa platinada no cabelo", 0.05)
    time.sleep(2)

    clear()

sing()