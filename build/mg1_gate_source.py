"""mg1_gate_source.py - the caption schedule of the mg1 film, read by gate.py.

This lane draws in HTML, so there is no draw call to read: the schedule below is generated
from build/specs/mg1.spec.json, the same file the renderer reads, and every line names the
window the caption is on screen in the encoded film. gate.py parses it with the same
expression it parses a studio film with.
"""

def schedule(S, c):
    if 0.00 <= t < 1.25: S.caption(c, "أشهر مشروب في العالم", em="مشروب")
    if 1.30 <= t < 2.10: S.caption(c, "شال اسمه من العلبة", em="شال")
    if 2.15 <= t < 4.00: S.caption(c, "ليه؟", em="ليه؟")
    if 4.00 <= t < 6.05: S.caption(c, "كتب اسمك مكانه", em="اسمك")
    if 6.15 <= t < 8.00: S.caption(c, "والناس بدأت تصوّر العلبة", em="تصوّر")
    if 8.00 <= t < 9.90: S.caption(c, "مش بيشتروا مشروب", em="مشروب")
    if 10.00 <= t < 12.00: S.caption(c, "بيشتروا حاجة مكتوب عليها اسمهم", em="اسمهم")
    if 12.00 <= t < 13.90: S.caption(c, "الاسم بيعمل حاجة", em="الاسم")
    if 14.00 <= t < 16.00: S.caption(c, "اللي شايفه حاسس إنه بتاعه", em="بتاعه")
    if 16.00 <= t < 17.95: S.caption(c, "متبيعش المنتج", em="المنتج")
    if 18.05 <= t < 20.00: S.caption(c, "بيع المكان اللي فيه اسمه", em="اسمه")
    if 20.00 <= t < 22.90: S.caption(c, "اللي شايف اسمه، بيشتريه.", em="بيشتريه")

ON_SCREEN = [
    "أشهر مشروب في العالم",
    "شال اسمه من العلبة",
    "ليه؟",
    "اسمك",
    "كتب اسمك مكانه",
    "والناس بدأت تصوّر العلبة",
    "مش بيشتروا مشروب",
    "بيشتروا حاجة مكتوب عليها اسمهم",
    "اسمه",
    "ملكه",
    "بيشاركه",
    "الاسم بيعمل حاجة",
    "اللي شايفه حاسس إنه بتاعه",
    "منتج",
    "اسم عميلك",
    "متبيعش المنتج",
    "بيع المكان اللي فيه اسمه",
    "اسمك",
    "اللي شايف اسمه، بيشتريه.",
    "أشهر مشروب في العالم",
]
