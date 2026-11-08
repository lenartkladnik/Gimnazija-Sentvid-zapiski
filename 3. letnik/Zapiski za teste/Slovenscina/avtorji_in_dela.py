import random
import numpy as np
import argparse

avtorji_in_dela = [['Balzac', 'Oče Goriot', 'epika', 'roman', 'realizem'], ['Flaubert', 'Gospa Bovary', 'epika', 'roman', 'realizem'], ['Zola', 'Beznica', 'epika', 'roman', 'realizem - naturalizem'], ['Maupassant', 'Nakit', 'epika', 'novela', 'realizem'], ['Gogolj', 'Plašč', 'epika', 'novela', 'realizem'], ['Dostojevski', 'Zločin in kazen', 'epika', 'roman', 'realizem'], ['Ibsen', 'Nora, Strahovi', 'dramatika', 'drama', 'realizem - naturalizem'], ['Heine', 'Lorelaj', 'lirika', 'pesem', 'romantika'], ['Leopardi', 'Sam sebi', 'lirika', 'pesem', 'romatika'], ['Lermontov', 'Jadro', 'lirika', 'pesem', 'romatika'], ['Puškin', 'Pesnik', 'lirika', 'pesem', 'romatika'], ['Macha', 'Maj', 'lirika', 'lirsko epska pesnitev', 'romatika'], ['Byron', 'Romanje grofa Harolda', 'epika/lirika', 'lirsko epska pesnitev', 'romatike'], ['Boccaccio', 'Novela o sokolu', 'epika', 'novela', 'renesansa'], ['Miquel de Cervantes', 'Don Kihot', 'epika', 'roman', 'renesansa'], ['Vergil', 'Eneida', 'epika', 'ep', 'antika (Rim)'], ['Moliere', 'Tartuffe', 'dramatika', 'komedija', 'klasicizem'], ['Josip Jurčič', 'Deseti brat, Telečja pečenka', 'epika', 'roman, novela', 'realizem na slovenskem'], ['Valentin Vodnik', 'Pesme za pokušino', 'lirika', 'pesem', 'razsvetljenstvo'], ['Petrarca', 'O blažen bodi čas pomladnih dni', 'lirika', 'sonet', 'renesansa'], ['Homer', 'Iliada, Odiseja', 'epika', 'ep', 'antika (Grčija)'], ['Sofokles', 'Antigona, Kralj Ojdip', 'dramatika', 'tragedija', 'antika (Grčija)'], ['Dante Alighieri', 'Božanska komedija', 'epika', 'ep', 'srednji vek'], ['William Shakespear', 'Hamlet', 'dramatika', 'tragedija', 'renesansa'], ['Anton Tomaž Linhart', 'Ta veseli dan ali Matiček se ženi', 'dramatika', 'komedija', 'razsvetljenstvo'], ['Ivan Cankar', 'Na klancu, Hlapci', 'epika / dramatika', 'roman / drama', 'moderna'], ['Prešeren', 'Pevcu', 'lirika', 'pesem', 'romatika']]

working_copy = avtorji_in_dela.copy()
first = True

print("0/0 [%]")

total = 0
score = 0
incorrect = []

parser = argparse.ArgumentParser()
parser.add_argument("-r", "--repeat", action="store_true")
args = parser.parse_args()

repeat = args.repeat

while True:
    try:
        if len(working_copy) == 0:
            break

        rand = random.randrange(len(working_copy))

        if repeat:
            sel = working_copy[rand]
        else:
            sel = working_copy.pop(rand)

        u = input("\r\033[2K" + sel[0] + ": ")
        print(f"\033[{1 if first else 2}A\r\033[2K{sel[0]}: {sel[1]} ({sel[2]}, {sel[3]}, {sel[4]})")

        correct_parts = set(sel[1].replace(", ", ",").lower().split(","))
        user_parts = set(u.lower().replace(", ", ",").split(","))
        correct_matches = len(correct_parts & user_parts)
        res = [True] * correct_matches + [False] * (len(correct_parts) - correct_matches)
        missed = correct_parts - user_parts
        for part in missed:
            incorrect.append(f"{sel[0]}: {part.title()}")

        score += sum(res)
        total += len(res)

        print(f"\033[2A\r\033[2K{score}/{total} [{'{:.2f}'.format(score/total*100)}%]\033[1B")


        first = False

    except KeyboardInterrupt:
        break

input("\033[2K\033[A")

print("\033[1A\r\033[0J", end="")
for i in set(incorrect):
    c = incorrect.count(i)

    print(f"- {i}{f' ({c})' if c > 1 else ''}")

