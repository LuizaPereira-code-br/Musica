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

    input("Pressione ENTER e dê play no vídeo do YouTube ao mesmo tempo...")

    start = time.time()

    def wait(t):
        delay = t - (time.time() - start)
        if delay > 0:
            time.sleep(delay)

    wait(42)
    write("Ela é problemática e eu também", 0.03)

    wait(45)
    write("E é por isso que nós dois juntos se dá muito bem", 0.03)

    wait(45)
    write("Ela surta e eu também", 0.03)

    wait(45)
    write("A raiva de nós dois juntos", 0.03)

    wait(45)
    write("Faz criar um buraco em Setealém", 0.02)

    wait(58)
    write("Ela fica linda com esse vestidinho preto", 0.03)

    wait(60)
    write("Esse tênis All Star, essa platinada no cabelo", 0.03)

    clear()
 
sing()