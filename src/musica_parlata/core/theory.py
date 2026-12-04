from fractions import Fraction

# Nomi delle 12 classi di altezze in italiano (notazione con diesis di default)
NOTE_NAMES_IT: tuple[str, ...] = (
    "Do",
    "Do diesis",
    "Re",
    "Re diesis",
    "Mi",
    "Fa",
    "Fa diesis",
    "Sol",
    "Sol diesis",
    "La",
    "La diesis",
    "Si",
)

# Durate musicali standard espresse come frazione di semibreve
DURATION_WHOLE = Fraction(1, 1)
DURATION_HALF = Fraction(1, 2)
DURATION_QUARTER = Fraction(1, 4)
DURATION_EIGHTH = Fraction(1, 8)
DURATION_SIXTEENTH = Fraction(1, 16)

DURATION_NAMES_IT: dict[Fraction, str] = {
    DURATION_WHOLE: "semibreve",
    DURATION_HALF: "minima",
    DURATION_QUARTER: "semiminima",
    DURATION_EIGHTH: "croma",
    DURATION_SIXTEENTH: "semicroma",
    Fraction(3, 4): "minima puntata",
    Fraction(3, 8): "semiminima puntata",
    Fraction(3, 16): "croma puntata",
}


def pitch_to_italian_name(pitch: int) -> str:
    """Converte un valore MIDI (0-127) nel nome italiano con ottava (es. 60 -> 'Do 4')."""
    if not 0 <= pitch <= 127:
        raise ValueError(f"Altezza MIDI fuori intervallo (0-127): {pitch}")
    note_name = NOTE_NAMES_IT[pitch % 12]
    octave = (pitch // 12) - 1
    return f"{note_name} {octave}"


def duration_to_italian_name(duration: Fraction) -> str:
    """Restituisce il nome italiano della figura musicale o la frazione equivalente."""
    if duration in DURATION_NAMES_IT:
        return DURATION_NAMES_IT[duration]
    return f"{duration.numerator} su {duration.denominator}"