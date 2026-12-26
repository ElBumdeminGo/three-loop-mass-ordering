"""Draw the fixed-sum example. Run with Python and reportlab from this folder.

For a README preview, use pdftoppm -r 216 -png -singlefile ordering.pdf ordering
Numbers in this plot are illustrative. verify.py checks the signs exactly.
"""
from math import sqrt
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas

D = 1943 / 1945
HB = 216 / 1945
HC = sqrt(3 * (1 - D**2))
FIRST = 1000 * 4 * (1 - D) / 3
W, H = 540, 237
ink, teal, amber = "#152D42", "#00766C", "#A94716"
gray, light = "#526576", "#D9E1E5"
pdf = Canvas("ordering.pdf", pagesize=(W, H), invariant=1)
pdf.setTitle("Bonding-level shift at fixed total coupling")
pdf.setAuthor("OpenAI Codex")
pdf.setFillColor(HexColor("#FFFFFF"))
pdf.rect(0, 0, W, H, fill=1, stroke=0)


def text(x, y, label, size=10, color=ink, bold=False, align="left"):
    pdf.setFillColor(HexColor(color))
    pdf.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    method = {"left": pdf.drawString, "center": pdf.drawCentredString,
              "right": pdf.drawRightString}[align]
    method(x, y, label)


def line(x, y, x2, y2, color, width=0.6, dash=()):
    pdf.setStrokeColor(HexColor(color))
    pdf.setLineWidth(width)
    pdf.setDash(list(dash))
    pdf.line(x, y, x2, y2)
    pdf.setDash([])


def X(h):
    return 49 + 465 * h / .12


def Y(s):
    return 118 + 43 * s


def shift(h):
    # One positive root of det(r I - C). d is held fixed over the sweep.
    lo, hi = 0., 3.
    for _ in range(54):
        r = (lo + hi) / 2
        if r**3 - (1 + 2*(D**2 + h**2))*r - 2*(D**2 - h**2) < 0:
            lo = r
        else:
            hi = r
    return 1000 * (2 - (lo + hi)/2)


def dot(h, s, color):
    pdf.setFillColor(HexColor(color))
    pdf.setStrokeColor(HexColor("#FFFFFF"))
    pdf.setLineWidth(1.2)
    pdf.circle(X(h), Y(s), 4.2, fill=1, stroke=1)


text(9, 218, "1000 × relative mass shift", 11, bold=True)
line(293, 221, 315, 221, teal, 2.2)
text(321, 217.5, "Full matrix", 10)
line(398, 221, 420, 221, gray, 1.4, (4, 3))
text(426, 217.5, "First order", 10)
for val in [-1.5, -1, -.5, 0, .5, 1, 1.5]:
    line(X(0), Y(val), X(.12), Y(val), light if val else ink, .5 if val else .95)
    text(39, Y(val)-3, f"{val:+.1f}" if val else "0", 9, gray, align="right")
for i in range(7):
    h = i * .02
    text(X(h), 24, f"{h:.2f}", 9, gray, align="center")
line(X(0), Y(FIRST), X(.12), Y(FIRST), gray, 1.25, (5, 3))
line(X(HC), Y(-1.75), X(HC), Y(0), gray, .7, (2, 2))
text(X(HC)+7, Y(0)+10, "Tie at h = 0.07853", 9.5, ink, True)
pdf.setLineCap(1)
for i in range(240):
    a, b = .12*i/240, .12*(i+1)/240
    line(X(a), Y(shift(a)), X(b), Y(shift(b)), teal, 2.35)
dot(0, shift(0), teal)
dot(HC, 0, ink)
dot(HB, shift(HB), amber)
text(X(0)+7, Y(shift(0))+9, "A   +1.371", 10, teal, True)
text(X(HB)-12, Y(shift(HB))-3, "B   -1.372", 10, amber, True, "right")
text(281, 5, "Coupling imbalance h   (one edge gains h, another loses h)", 10, ink,
     align="center")
pdf.showPage()
pdf.save()
