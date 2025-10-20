#!/usr/bin/env python
footer = "@galgodon@fedigroups.social #galgenmasto #galgenfedi"
show_nicht_dabei = True  # sollen alle geratenen Buchstaben gezeigt werden?
nicht_dabei_message = "Nicht dabei:"


import sys


def get_result_phrase(phrase, letters):
    result_phrase = ''

    for i in range(len(phrase)):
        if phrase[i] == ' ':
            result_phrase += ' '
        elif phrase[i] in letters:
            result_phrase += phrase[i]
        else:
            result_phrase += '_'
        result_phrase += ' '

    return result_phrase


def get_wrong_guesses(phrase, letters):
    if len(letters) == 0:
        return '\n\n'

    wrong_guesses = []
    for letter in letters:
        if letter not in phrase:
            wrong_guesses.append(letter)
    return nicht_dabei_message + ' ' + ', '.join(wrong_guesses) + '\n\n'


def help():
    print(f"""
Galgenmasto. Ein Werkzeug fuer Galgenbauer.

          Nutzt '{sys.argv[0]} "Phrase, die geraten werden soll" "bereits geratene Buchstaben"',
          beispielsweise: 

                     galgenmasto.py "Jamboree on the internet" renixyz

          Als Ausgabe kommt dann:
          -----------------------
          _ _ _ _ _ R E E   _ N   _ _ E   I N _ E R N E _ 

          Nicht dabei: X, Y, Z

          @galgodon@fedigroups.social #galgenmasto #galgenfedi
          -----------------------

          Ganz oben in der python-Datei koennt ihr minimalen Kram konfigurieren:
          footer: was soll in der letzten Zeile stehen?
          show_nicht_dabei: True oder False, sollen falsch geratene Buchstaben aufgezaehlt werden?
          nicht_dabei_message: wenn diese Buchstaben gezeigt werden, welcher Text soll davor stehen?

          Die Idee zu diesem Tool stammt von @NerdImNetz@troet.cafe
          unter https://troet.cafe/@NerdImNetz/115404670963418001.

          """)


if __name__ == "__main__":
    arguments = sys.argv
    script_name = sys.argv[0]

    if len(sys.argv) < 2 or len(sys.argv) >3:
      help()
      exit(0)

    phrase = sys.argv[1].upper()
    try:
        letters = "".join(set(sys.argv[2].upper()))
    except IndexError:
        letters = ''
        show_nicht_dabei = False

    result_phrase = get_result_phrase(phrase, letters)
    wrong_guesses = get_wrong_guesses(phrase, letters) if show_nicht_dabei else ''

    message = f"""{result_phrase}

{wrong_guesses}{footer}"""

    print(message)
