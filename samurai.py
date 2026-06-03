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

    write("Ai, quanto querer", 0.09)
    write("Cabe em meu coração", 0.09)

    console.print()
    time.sleep(1)

    write("Ai, me faz sofrer", 0.09)
    write("Faz que me mata, e se não mata, fere", 0.08, "blue")

    console.print()
    time.sleep(1)

    write("Vai, sem me dizer", 0.09)
    write("Na casa da paixão", 0.09)

    console.print()
    time.sleep(1)

    write("Sai quando bem quer", 0.09)
    write("Traz uma praga e me afaga a pele", 0.08, "blue")
    
    console.print()
    time.sleep(1)

    write("Crescei, luar", 0.09)
    write("Pra iluminar as trevas fundas da paixão", 0.08)

    console.print()
    time.sleep(1)

    write("Eu quis lutar contra o poder do amor", 0.08)
    write("Caí nos pés do vencedor", 0.09)

    console.print()
    time.sleep(1)

    write("Para ser o serviçal de um samurai", 0.08, "blue")

    console.print()
    time.sleep(1)

    write("Mas eu tô tão feliz!", 0.09)
    write("Dizem que o amor atrai", 0.09)

    console.print()
    time.sleep(1)

    console.print()
    time.sleep(1)

    write("Yeah, yeah", 0.12, "blue")

    time.sleep(3)

    clear()

sing()