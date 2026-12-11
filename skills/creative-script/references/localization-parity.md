# Arabic and English parity (folded from the game-studio pack, localization)

Source: the game pack's `localization-specialist` discipline. Adapted: we ship one Arabic cut and one
English parity cut of the same film, so the question is whether the two say the same thing and
whether either breaks its own script direction.

## 1. Parity is meaning, not word count

The two cuts must deliver the same idea, the same verdict and the same payoff position. They need
not have the same number of words: Arabic is more compact in speech and longer in script.

## 2. Numerals and direction

- Arabic-Indic numerals (٠١٢٣٤٥٦٧٨٩) read left to right inside right-to-left text. A number must never
  be reversed by the renderer; check it on the encoded frame, not in the string.
- A mixed string ("يوم 58") must not break: the label, the space and the digits keep their order.
- Mirrored staging is a directing choice, not a translation one. If the English cut flips the
  composition, say so; do not flip it silently.

## 3. Text expansion and fit

Arabic script at the same point size occupies less width but more height. Every on-screen string is
measured at the film's resolution for: inside the safe area, clear of the platform UI band, no
collision with a prop, and legible at phone size.

## 4. The check

Both cuts pass the same gate and the same scorecard. A parity cut that fails a check the main cut
passes is a defect in the parity cut, not a lane difference.
