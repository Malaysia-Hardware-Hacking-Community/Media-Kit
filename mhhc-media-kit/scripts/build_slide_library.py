"""Build each MHHC presentation layout once per theme and publish it by name."""

import re

from build_slides import CONTACTS, MONO, base_presentation
from export_designs import URL
from pptx.enum.shapes import PP_PLACEHOLDER as PH
from slide_data import DATA_KEYS
from slide_files import export
from slide_layout import OUT, Layout

WEB = "https://" + URL
GROUPS = ("Opening", "Talks", "Visuals", "Planning", "Data", "Workshops", "Discussion", "Closing")


def stem(index, name):
    return f"{index:02}-" + re.sub("[^a-z0-9]+", "-", name.lower()).strip("-")


class Library:
    def __init__(self, mode):
        self.prs, palette = base_presentation()
        self.mode, self.colors = mode, palette[mode]
        self.prs.core_properties.title = "MHHC slides / " + mode.title()
        self.pages = []
        self.groups = {}

    def page(self, name, title="", note="", *, data=False):
        page = Layout(self.prs, name, self.mode, self.colors)
        self.pages.append(page)
        if title:
            page.header(self.section, title, note, sample_data=data)
        return page

    def build(self):
        for self.section, create in zip(
            GROUPS, (opening, talks, visuals, planning, data, workshops, discussion, closing), strict=True
        ):
            self.groups[self.section] = len(self.pages)
            create(self)
        slides = [p.finish() for p in self.pages]
        for shape in slides[1].placeholders:
            if shape.name in self.groups:
                shape.click_action.target_slide = slides[self.groups[shape.name]]
        for slide in slides[2:]:
            for shape in slide.placeholders:
                if shape.name == "Community":
                    shape.click_action.target_slide = slides[1]
        return [(stem(i, s.name), s.name) for i, s in enumerate(slides, 1)]


def rows(s, entries):
    step = 312 / len(entries)
    for i, (tag, title, detail) in enumerate(entries, 1):
        y = 151 + step * (i - 1)
        s.block(48, y)
        s.mono(f"Label {i}", tag, 48, y + step / 2 - 11, 138, 15, tone="ink")
        s.text(f"Heading {i}", title, 203, y + step / 2 - 17, 269, 40, 23, bold=True)
        s.text(f"Detail {i}", detail, 492, y + step / 2 - 13, 420, 40, 19, tone="dim")


def columns(s, items):
    width = 888 / len(items)
    for i, (tag, title, body) in enumerate(items):
        x = 48 + i * width
        s.block(x, 158, width - 24, 2, "ink")
        s.mono(f"Label {i + 1}", tag, x, 178, width - 24, 14)
        s.text(f"Heading {i + 1}", title, x, 229, width - 24, 86, 30, bold=True)
        s.text(f"Body {i + 1}", body, x, 313, width - 30, 145, 22)


def poster(s, title, detail, kicker, art=""):
    s.texture()
    s.text("Title", title, 46, 146, 590 if art else 864, 166, 64, bold=True)
    s.text("Subtitle", detail, 49, 338, 565 if art else 820, 85, 25)
    s.mono("Section", kicker, 48, 34, 546, 14, tone="ink")
    s.text("Community", "MHHC", 720, 30, 192, 35, 18, face="Michroma", align="r")
    s.block(48, 72)
    if art:
        s.picture(art.replace("-", " ").title(), art, 603, 160, 314)
    s.mono("Website", URL, 48, 487, 340, 14, link=WEB)


def opening(b):
    s = b.page("Main slide")
    s.texture()
    s.text("Title", "HARDWARE\nHACKING", 45, 155, 502, 128, 44, face="Michroma")
    s.text("Subtitle", "A first look at the workbench", 48, 303, 487, 85, 28)
    s.mono("Series", "MALAYSIA HARDWARE HACKING COMMUNITY", 48, 35, 670, 14, tone="ink")
    s.mono("Session", "WORKSHOP", 696, 35, 216, 14, align="r", tone="ink")
    s.block(48, 74)
    s.logo("logo-full", 532, 90, 386)
    s.block(48, 466)
    s.text("Presenter", "[Presenter name]", 48, 481, 526, 42, 21, bold=True)
    s.mono("Date", "[Date]", 618, 486, 294, 15, align="r", tone="ink")

    s = b.page("Table of contents", "Table of contents", "MHHC slide library")
    for i, topic in enumerate(GROUPS):
        x, y = 48 + 448 * (i // 4), 149 + 78 * (i % 4)
        s.block(x, y, 416)
        s.mono(f"Index {i + 1}", f"{i + 1:02}", x, y + 26, 60, 16)
        s.text(topic, topic, x + 73, y + 17, 326, 51, 30, bold=True)

    s = b.page("Agenda", "Today’s workshop", "60 minutes")
    rows(
        s,
        [
            ("10.00", "Introductions", "Meet your partner and choose a board."),
            ("10.10", "Walkthrough", "Trace a button press to the LED."),
            ("10.25", "Pair exercise", "Make the light blink at two speeds."),
            ("10.50", "Show and tell", "Compare results and ask questions."),
        ],
    )
    s = b.page("Speaker introduction", "Meet your speaker")
    s.block(48, 144, 320, 320, "soft")
    s.picture("Speaker portrait", "neo-ring", 48, 191, 320)
    s.mono("Role", "WORKSHOP LEAD", 419, 165, 489, 15)
    s.text("Speaker name", "[Speaker name]", 418, 217, 494, 72, 44, bold=True)
    s.text("Biography", "[Organisation and role]\n[What you build or teach]", 420, 301, 480, 105, 24)
    s.mono("Handle", "[Contact or profile]", 420, 418, 483, 14)

    s = b.page("Team", "Your workshop team")
    for i, (art, role, task) in enumerate(
        [
            ("arduino-nano", "Host", "Introductions and timing"),
            ("digital-multimeter", "Mentor", "Circuit questions"),
            ("logic-analyser", "Facilitator", "Equipment and setup"),
        ]
    ):
        x = 48 + 296 * i
        s.block(x, 145, 272, 158, "soft")
        s.picture(f"{role} portrait", art, x + 26, 147, 220)
        s.text(f"Name {i + 1}", "[Name]", x, 326, 265, 47, 29, bold=True)
        s.mono(f"Role {i + 1}", role.upper(), x, 378, 270, 14)
        s.text(f"Task {i + 1}", task, x, 415, 271, 48, 18)
    s = b.page("Learning objectives", "What you’ll learn", "Button and LED lab")
    for i, objective in enumerate(
        [
            "Identify the input and output on a board.",
            "Predict what the LED will do before each test.",
            "Record the result and explain any difference.",
        ]
    ):
        y = 152 + i * 104
        s.block(48, y)
        s.mono(f"Number {i + 1}", f"{i + 1:02}", 48, y + 28, 102, 31)
        s.text(f"Objective {i + 1}", objective, 166, y + 33, 746, 60, 27, bold=True)


def talks(b):
    s = b.page("Section divider")
    s.texture()
    s.text("Title", "Reading a signal", 46, 317, 866, 94, 59, bold=True)
    s.mono("Section number", "01", 43, 53, 434, 154, tone="ink")
    s.logo("mark", 702, 28, 223)
    s.block(48, 292)
    s.text("Subtitle", "From a button press to a change in voltage", 48, 415, 858, 65, 26)
    s = b.page("Title and content", "What is a digital input?", "Microcontroller basics")
    s.text("Lead", "A digital input reads one of two states.", 48, 157, 853, 54, 32, bold=True)
    s.text(
        "Body",
        "The board calls these states HIGH and LOW. Which one means “pressed” depends on how the button is wired.",
        48,
        236,
        756,
        142,
        26,
    )
    s.block(48, 388)
    s.mono("Prompt", "TRY IT", 48, 415, 127, 15)
    s.text("Question", "Which state does the board report at rest?", 187, 409, 723, 52, 23)
    columns(
        b.page("Two columns", "Input and output", "Two roles on the same board"),
        [
            (
                "01   /   IN",
                "Button",
                "Pressing the switch changes the voltage that the input pin reads.",
            ),
            ("02   /   OUT", "LED", "The board changes the output pin to turn the light on or off."),
        ],
    )
    columns(
        b.page("Three columns", "One pass through the loop"),
        [
            ("01", "Read", "The board checks the state of the button."),
            ("02", "Decide", "The program chooses whether the LED should be on."),
            ("03", "Write", "The board sets the output. The loop starts again."),
        ],
    )
    s = b.page("Problem and solution", "One press, several counts", "Switch bounce")
    for i, (label, message) in enumerate(
        [
            ("PROBLEM", "The metal contacts bounce. One press can look like several quick taps."),
            ("SOLUTION", "Wait for the input to settle before counting the new state."),
        ]
    ):
        y = 151 + i * 158
        s.block(48, y, 864, 140, "soft" if i == 0 else "ink")
        s.mono(f"Label {i + 1}", label, 74, y + 29, 198, 15, tone="ink" if not i else "paper")
        s.text(
            f"Explanation {i + 1}",
            message,
            300,
            y + 25,
            581,
            104,
            24,
            bold=True,
            tone="ink" if not i else "paper",
        )
    s = b.page("Key message")
    poster(
        s,
        "Change one thing\nat a time.",
        "Keep the rest of the circuit the same and record what changed.",
        "BENCH NOTES",
    )
    s = b.page("Quotation")
    s.texture()
    s.text(
        "Title", "“What would I expect to see if the button worked?”", 45, 131, 825, 231, 53, bold=True
    )
    s.block(48, 388)
    s.text("Attribution", "[Speaker name]", 48, 414, 511, 56, 25, bold=True)
    s.mono("Source", "[Talk or interview]", 551, 420, 361, 15, align="r")
    s.logo("mark", 39, 19, 77)


def visuals(b):
    s = b.page("Image with caption")
    s.block(0, 0, 599, 540, "soft")
    s.text("Title", "Inside a\nbreadboard", 635, 160, 285, 113, 38, bold=True)
    s.picture("Solderless breadboard", "breadboard", 0, 60, 599)
    s.mono("Figure", "FIG. 01", 637, 104, 265, 15)
    s.text(
        "Caption", "Metal clips beneath the holes connect groups of five sockets.", 637, 291, 275, 135, 22
    )
    s.block(637, 437, 270)
    s.mono("Credit", "MHHC PARTS LIBRARY", 637, 458, 265, 12)
    s = b.page("Image and text", "What does this meter read?", "Equipment guide")
    s.block(48, 149, 425, 311, "soft")
    s.picture("Digital multimeter", "digital-multimeter", 51, 158, 418)
    s.mono("Category", "TOOL  /  01", 518, 169, 386, 15)
    s.text("Heading", "Digital multimeter", 517, 212, 395, 62, 31, bold=True)
    s.text(
        "Description",
        "A meter can measure voltage, current and resistance. The dial selects which quantity the display shows.",
        518,
        278,
        380,
        181,
        22,
    )
    s = b.page("Gallery", "Boards at the workbench", "Board identification")
    for i, (art, label, detail) in enumerate(
        [
            ("arduino-uno-r3", "Arduino Uno R3", "Full-size board"),
            ("arduino-nano", "Arduino Nano", "Breadboard format"),
            ("esp32-devkit", "ESP32 DevKit", "Wireless development"),
        ]
    ):
        x = 48 + 296 * i
        s.picture(label, art, x, 155, 272)
        s.block(x, 359, 272)
        s.text(f"Board {i + 1}", label, x, 378, 270, 43, 25, bold=True)
        s.text(f"Description {i + 1}", detail, x, 423, 270, 38, 18, tone="dim")
    s = b.page("Before and after", "A cleaner button signal", "Illustrative trace")
    for i, (label, detail, rises) in enumerate(
        [
            ("Before", "The input changes several times.", (54, 70, 79, 91, 104, 127, 136)),
            ("After", "The program records one press.", (154,)),
        ]
    ):
        x = 48 + i * 448
        s.text(f"Stage {i + 1}", label, x, 151, 415, 50, 29, bold=True)
        s.block(x, 224, 416, 150, "soft")
        left = x + 22
        y = 334
        for edge in rises:
            s.block(left, y, x + edge - left, 3, "ink")
            s.block(x + edge, 261, 3, 76, "ink")
            left = x + edge
            y = 261 if y == 334 else 334
        s.block(left, y, x + 394 - left, 3, "ink")
        s.text(f"Caption {i + 1}", detail, x, 405, 413, 49, 21)
    s = b.page("Website showcase", "The MHHC library", "Website tour")
    s.picture("MHHC library home page", "library.png", 48, 153, 496, 310)
    s.mono("Category", "ONLINE RESOURCES", 586, 164, 326, 14)
    s.text("Heading", "Find your next\nbench project", 585, 214, 326, 99, 34, bold=True)
    s.text("Description", "Browse by topic or filter lessons by level.", 586, 331, 324, 77, 21)
    s.mono("Path", "/resources/library/", 586, 429, 325, 15, link=WEB + "/resources/library/")
    s = b.page("Full image")
    s.picture("MHHC website home page", "home.png", 0, 0, 960, 540)
    s = b.page("Annotated hardware", "Anatomy of a development board", "Arduino Uno R3")
    s.picture("Arduino Uno R3 board diagram", "arduino-uno-r3", 47, 139, 479)
    for i, (part, detail) in enumerate(
        [
            ("USB port", "Connects the board to a computer."),
            ("Pin headers", "Let you plug in jumper wires."),
            ("Microcontroller", "Runs the program you upload."),
        ]
    ):
        y = 149 + 106 * i
        s.block(551, y, 361)
        s.text(f"Part {i + 1}", part, 551, y + 12, 359, 45, 24, bold=True)
        s.text(f"Function {i + 1}", detail, 551, y + 58, 362, 45, 18, tone="dim")


def planning(b):
    s = b.page("Executive summary", "A shared kit for every pair", "Workshop proposal", data=True)
    s.text("Recommendation", "Prepare 12 kits for a class of 24.", 48, 163, 851, 73, 44, bold=True)
    s.text(
        "Rationale",
        "Two people can share one board and swap roles halfway through the exercise.",
        48,
        250,
        730,
        103,
        25,
    )
    for i, (tag, value) in enumerate(
        [("COST", "RM 240"), ("LEAD", "Workshop team"), ("DECISION", "Approve the order")]
    ):
        x = 48 + i * 296
        s.block(x, 369, 272)
        s.mono(f"Label {i + 1}", tag, x, 388, 270, 13)
        s.text(f"Value {i + 1}", value, x, 421, 269, 47, 24, bold=True)
    s = b.page("Project overview", "A light meter for the workbench", "Project brief")
    s.text("Goal", "Compare the light at two places on the bench.", 48, 157, 486, 154, 35, bold=True)
    s.text(
        "Scope",
        "Use a sensor to collect readings and a small screen to show the difference.",
        48,
        337,
        431,
        117,
        23,
    )
    s.picture("OLED display", "ssd1306-oled", 538, 164, 371)
    s = b.page("Case study", "Why did the counter jump?", "Worked example")
    rows(
        s,
        [
            ("01", "Observation", "A single press adds several counts."),
            ("02", "Test", "Compare the raw input with the count."),
            ("03", "Finding", "The contacts move as they settle."),
            ("04", "Change", "Count only a stable change of state."),
        ],
    )
    s = b.page("Process diagram", "From idea to prototype")
    for i, (tag, body) in enumerate(
        [
            ("Define", "Choose one question."),
            ("Build", "Make a small test circuit."),
            ("Test", "Compare the result with your prediction."),
            ("Share", "Show the circuit and your notes."),
        ]
    ):
        x = 48 + i * 223
        s.block(x, 155, 195, 91, "ink")
        s.mono(f"Step {i + 1}", f"0{i + 1}", x + 17, 176, 157, 34, tone="paper")
        if i < 3:
            s.block(x + 195, 200, 28, 2, "ink")
        s.text(f"Stage {i + 1}", tag, x, 272, 193, 49, 28, bold=True)
        s.text(f"Action {i + 1}", body, x, 343, 193, 112, 21)
    s = b.page("Timeline", "Preparing the workshop", "Milestones")
    s.block(48, 281, 864, 2, "ink")
    for i, (date, title, detail) in enumerate(
        [
            ("WEEK 01", "Scope", "Agree on a build."),
            ("WEEK 03", "Prototype", "Test one kit."),
            ("WEEK 06", "Rehearsal", "Time the exercise."),
            ("WEEK 08", "Workshop", "Run the lab."),
        ]
    ):
        x = 48 + 221 * i
        s.mono(f"Date {i + 1}", date, x, 225, 197, 17)
        s.block(x, 274, 16, 16, "ink")
        s.text(f"Milestone {i + 1}", title, x, 318, 198, 50, 26, bold=True)
        s.text(f"Detail {i + 1}", detail, x, 377, 195, 64, 19)
    columns(
        b.page("Roadmap", "Building a workshop series"),
        [
            ("NOW", "Pilot", "Try the button exercise with one small group."),
            ("NEXT", "Refine", "Rewrite any steps that needed a mentor’s help."),
            ("LATER", "Publish", "Share the parts list, code and teaching notes."),
        ],
    )
    s = b.page("Decision matrix", "Which ideas should we try first?", "Impact and effort")
    for i, (label, action) in enumerate(
        [
            ("HIGH IMPACT  /  LOW EFFORT", "Label each kit"),
            ("HIGH IMPACT  /  HIGH EFFORT", "Build a test fixture"),
            ("LOW IMPACT  /  LOW EFFORT", "Sort spare parts"),
            ("LOW IMPACT  /  HIGH EFFORT", "Redesign the box"),
        ]
    ):
        x, y = 48 + 440 * (i % 2), 151 + 161 * (i // 2)
        s.block(x, y, 424, 146, "ink" if i == 0 else "soft")
        tone = "paper" if i == 0 else "ink"
        s.mono(f"Quadrant {i + 1}", label, x + 20, y + 26, 385, 13, tone=tone)
        s.text(f"Idea {i + 1}", action, x + 20, y + 74, 381, 55, 27, bold=True, tone=tone)
    s = b.page("Status report", "Workshop readiness", "Weekly review", data=True)
    rows(
        s,
        [
            ("DONE", "Venue", "The room is booked."),
            ("IN PROGRESS", "Equipment", "Eight of twelve kits are ready."),
            ("BLOCKED", "Printing", "The handout needs a final review."),
            ("NEXT", "Rehearsal", "Run the lab with a second mentor."),
        ],
    )
    s = b.page("Decision request", "Which format should we run?", "Decision for the organising team")
    s.block(48, 156, 338, 295, "ink")
    s.mono("Label", "RECOMMENDATION", 73, 186, 288, 14, tone="paper")
    s.text("Recommendation", "Run a\npair build.", 72, 247, 287, 162, 43, bold=True, tone="paper")
    for i, (title, detail) in enumerate(
        [
            ("Benefit", "Twice as many people can use the kits."),
            ("Trade-off", "Each person gets less time at the board."),
            ("Decision", "Confirm the format before sign-up opens."),
        ]
    ):
        y = 155 + 104 * i
        s.text(f"Heading {i + 1}", title, 433, y + 4, 474, 42, 24, bold=True)
        s.text(f"Detail {i + 1}", detail, 433, y + 51, 470, 44, 20)


def data(b):
    s = b.page("Big number", "Workshop attendance", "Attendance by session", data=True)
    s.text("Metric", "86%", 38, 136, 518, 238, 169, bold=True)
    s.text("Meaning", "60 of 70 registered participants attended.", 570, 203, 338, 161, 32, bold=True)
    s.block(48, 399)
    s.mono("Calculation", "60 / 70   ·   ROUNDED TO THE NEAREST PERCENT", 48, 431, 844, 14)
    s = b.page("Metrics dashboard", "Workshop at a glance", "Registration summary", data=True)
    for i, (value, label, detail) in enumerate(
        [
            ("70", "Registrations", "Across four sessions"),
            ("60", "Participants", "Ten people were absent"),
            ("12", "Kits", "Two people per kit"),
        ]
    ):
        x = 48 + i * 296
        s.block(x, 157, 272, 2, "ink")
        s.text(f"Value {i + 1}", value, x - 3, 197, 274, 129, 90, bold=True)
        s.text(f"Metric {i + 1}", label, x, 346, 272, 54, 28, bold=True)
        s.text(f"Context {i + 1}", detail, x, 405, 270, 51, 18, tone="dim")
    examples = {
        "data-table": ("Data table", "Workshop check-in", "Attendance by session"),
        "comparison-table": ("Comparison table", "Workshop formats", "Three ways to run a session"),
        "bill-of-materials": (
            "Bill of materials",
            "Bill of materials",
            "12 kits · Malaysian ringgit (RM)",
        ),
        "budget": ("Budget", "Workshop budget", "Variance = actual minus planned · RM"),
        "risk-register": ("Risk register", "Event risk register", "Planning risks, responses and owners"),
        "column-chart": (
            "Column chart",
            "Monthly attendance",
            "Participants per month · January to June",
        ),
        "bar-chart": ("Bar chart", "Topic preferences", "Votes by topic · 70 responses"),
        "line-chart": ("Line chart", "Registration pace", "Cumulative registrations by week"),
        "doughnut-chart": ("Doughnut chart", "Budget allocation", "Share of RM 600 planned spend"),
        "scatter-plot": (
            "Scatter plot",
            "Session length and attendance",
            "Session length in minutes · participants",
        ),
        "gantt-chart": ("Gantt chart", "Workshop schedule", "Eight-week plan"),
    }
    if tuple(examples) != DATA_KEYS:
        raise ValueError("Missing table or chart layout")
    for key, labels in examples.items():
        page = b.page(*labels, data=True)
        page.data_key = key
        kind = (
            PH.TABLE
            if key
            in (
                "data-table",
                "comparison-table",
                "bill-of-materials",
                "budget",
                "risk-register",
                "gantt-chart",
            )
            else PH.CHART
        )
        page.field(labels[0], kind, 48, 152, 864, 314)


def workshops(b):
    s = b.page("System architecture", "From button to light", "Functional diagram")
    for i, (label, art, role) in enumerate(
        [
            ("Input", "momentary-pushbutton", "Button"),
            ("Controller", "arduino-nano", "Arduino Nano"),
            ("Output", "led-red-5", "LED"),
        ]
    ):
        x = 48 + 304 * i
        s.mono(f"Role {i + 1}", label.upper(), x, 157, 244, 15, align="ctr")
        s.picture(role, art, x, 202, 246)
        s.text(f"Name {i + 1}", role, x, 405, 244, 46, 25, bold=True, align="ctr")
        if i < 2:
            s.block(x + 242, 287, 66, 2, "ink")
            s.block(x + 303, 284, 8, 8, "ink")
    s = b.page("Equipment checklist", "What’s in the kit?", "One set per pair")
    for i, (name, art, quantity) in enumerate(
        [
            ("Breadboard", "breadboard", "1"),
            ("Controller", "arduino-nano", "1"),
            ("Button", "momentary-pushbutton", "1"),
            ("Resistor", "resistor", "2"),
            ("LED", "led-red-5", "2"),
            ("Meter", "digital-multimeter", "1"),
        ]
    ):
        x, y = 48 + 444 * (i % 2), 149 + 106 * (i // 2)
        s.block(x, y, 420)
        s.picture(name, art, x, y + 9, 123)
        s.text(f"Part {i + 1}", name, x + 142, y + 33, 204, 52, 23, bold=True)
        s.mono(f"Quantity {i + 1}", quantity, x + 362, y + 36, 45, 18, align="r", tone="ink")
    s = b.page("Demonstration")
    poster(s, "Watch the\nLED blink", "Compare the two blink rates.", "LIVE DEMO", "arduino-uno-r3")
    s = b.page("Code sample", "Calculating the blink rate", "Python")
    s.block(48, 150, 570, 311, "soft")
    s.mono("File", "blink.py", 73, 175, 522, 14)
    s.block(73, 208, 520)
    s.text(
        "Code",
        "on_ms = 250\noff_ms = 750\nperiod_ms = on_ms + off_ms\nprint(1000 / period_ms)",
        73,
        241,
        516,
        190,
        20,
        face=MONO,
    )
    s.mono("Label", "RESULT", 661, 171, 250, 14)
    s.text("Output", "1 Hz", 659, 204, 250, 82, 48, bold=True)
    s.text("Explanation", "The LED completes one full cycle every second.", 661, 316, 246, 116, 21)
    s = b.page("Terminal output", "Reading the test output", "Python · sample run")
    s.block(48, 150, 864, 250, "ink")
    s.text("Terminal", "$ python blink.py\n1.0", 76, 182, 796, 174, 25, face=MONO, tone="paper")
    s.text("Interpretation", "The program prints the number of cycles per second.", 48, 424, 854, 48, 22)
    s = b.page("Lab instructions", "Try two blink rates", "Pair exercise · 10 minutes")
    rows(
        s,
        [
            ("01", "Predict", "What does the LED do at 1 Hz?"),
            ("02", "Set the delay", "Use 250 ms on and 750 ms off."),
            ("03", "Compare", "Halve both delays and watch again."),
            ("04", "Record", "Note the two rates in your lab book."),
        ],
    )
    s = b.page("Troubleshooting", "The LED stays dark", "Bench checklist")
    for i, (question, answer) in enumerate(
        [
            ("Does the board respond?", "Check that the board appears in the editor."),
            ("Did the upload finish?", "Look for the success message in the log."),
            ("Is this the right pin?", "Compare the code with the board label."),
        ]
    ):
        y = 151 + 104 * i
        s.block(48, y)
        s.mono(f"Number {i + 1}", f"{i + 1:02}", 48, y + 38, 63, 17)
        s.text(f"Question {i + 1}", question, 132, y + 33, 338, 55, 23, bold=True)
        s.text(f"Action {i + 1}", answer, 480, y + 36, 432, 58, 19)
    s = b.page("Experiment results", "Did the prediction hold?", "Illustrative readings", data=True)
    s.text(
        "Hypothesis", "Halving both delays should double the blink rate.", 48, 147, 835, 82, 27, bold=True
    )
    for i, (case, detail, result) in enumerate(
        [
            ("ORIGINAL", "250 ms on  /  750 ms off", "1 Hz"),
            ("HALVED", "125 ms on  /  375 ms off", "2 Hz"),
        ]
    ):
        y = 238 + 112 * i
        s.block(48, y)
        s.mono(f"Case {i + 1}", case, 48, y + 42, 164, 15)
        s.mono(f"Timing {i + 1}", detail, 231, y + 40, 449, 18, tone="ink")
        s.text(f"Reading {i + 1}", result, 682, y + 20, 227, 73, 45, bold=True, align="r")
    s = b.page("Break")
    poster(
        s,
        "Back in\n10 minutes",
        "We’ll compare results when everyone is back.",
        "WORKSHOP BREAK",
        "neo-ring",
    )


def discussion(b):
    s = b.page("Quiz", "What’s the new blink rate?", "Quick check")
    s.text(
        "Question",
        "An LED stays on for 125 ms and off for 375 ms. How many cycles does it complete in one second?",
        48,
        161,
        838,
        133,
        28,
        bold=True,
    )
    for i, option in enumerate(("0.5 Hz", "1 Hz", "2 Hz")):
        x = 48 + 296 * i
        s.block(x, 328, 272, 115, "soft")
        s.mono(f"Letter {i + 1}", chr(65 + i), x + 19, 373, 47, 17)
        s.text(f"Answer {i + 1}", option, x + 75, 359, 193, 68, 35, bold=True)
    s = b.page("Answer reveal", "Two cycles per second", "Quick check")
    s.block(48, 150, 285, 306, "ink")
    s.mono("Answer", "C", 72, 175, 217, 19, tone="paper")
    s.text("Value", "2 Hz", 71, 263, 248, 117, 78, bold=True, tone="paper")
    s.mono("Period", "125 ms + 375 ms = 500 ms", 379, 182, 520, 20, tone="ink")
    s.block(379, 247, 529)
    s.mono("Frequency", "1,000 ms / 500 ms = 2", 379, 282, 520, 20, tone="ink")
    s.text("Explanation", "Each cycle takes half a second.", 379, 370, 513, 70, 24, bold=True)
    s = b.page("Group discussion", "Compare your results", "Small groups · 5 minutes")
    s.text("Question", "What changed when you halved both delays?", 48, 154, 785, 148, 45, bold=True)
    s.block(48, 335)
    s.mono("Prompt", "DISCUSS", 48, 369, 155, 16)
    s.text(
        "Instructions",
        "Ask a partner to describe the pattern. Compare their explanation with your timing notes.",
        221,
        364,
        688,
        100,
        22,
    )
    s = b.page("Questions and answers")
    poster(s, "Questions?", "Tell us what you tried and what you saw.", "Q&A", "logic-analyser")
    s = b.page("Key takeaways", "Three things to remember")
    for i, (title, summary) in enumerate(
        [
            ("Input", "A button changes the state a board reads."),
            ("Timing", "One cycle includes both on and off time."),
            ("Testing", "Changing one setting helps isolate its effect."),
        ]
    ):
        y = 153 + 103 * i
        s.block(48, y)
        s.text(f"Concept {i + 1}", title, 48, y + 25, 218, 65, 32, bold=True)
        s.text(f"Takeaway {i + 1}", summary, 307, y + 32, 604, 58, 23)
    s = b.page("Next steps", "After the workshop", "Follow-up")
    rows(
        s,
        [
            ("TODAY", "Save your notes", "Record the settings and the result."),
            ("THIS WEEK", "Run another test", "Try one more timing pattern."),
            ("NEXT MEETUP", "Show your build", "Bring a photo or a working demo."),
        ],
    )


def closing(b):
    s = b.page("Call to action")
    s.texture()
    s.text("Title", "Bring a project\nto the next meetup.", 46, 116, 860, 177, 60, bold=True)
    s.text("Subtitle", "Find a date and venue on the events page.", 48, 327, 808, 80, 27)
    s.block(48, 421)
    s.mono("Events", URL + "/events/", 48, 460, 809, 23, link=WEB + "/events/")
    s.logo("logo-horizontal", 46, 7, 255)
    s = b.page("Partners and credits", "With thanks to our partners")
    for i, (role, note) in enumerate(
        [
            ("HOST", "[Venue partner]"),
            ("EQUIPMENT", "[Kit partner]"),
            ("MENTORS", "[Community partner]"),
        ]
    ):
        x = 48 + i * 296
        s.block(x, 154, 272, 171, "soft")
        s.field(f"Partner logo {i + 1}", PH.PICTURE, x + 21, 162, 230, 153)
        s.mono(f"Contribution {i + 1}", role, x, 353, 269, 14)
        s.text(f"Partner {i + 1}", note, x, 401, 278, 65, 23, bold=True)
    s = b.page("Resources", "Keep learning", "MHHC web resources")
    for i, (title, route) in enumerate(
        [
            ("Library", "/resources/library/"),
            ("Learning paths", "/resources/roadmaps/"),
            ("Signals and control", "/resources/library/signals/"),
            ("Events", "/events/"),
        ]
    ):
        y = 152 + i * 78
        s.block(48, y)
        s.text(f"Resource {i + 1}", title, 48, y + 20, 324, 49, 25, bold=True, link=WEB + route)
        s.mono(f"Path {i + 1}", route, 391, y + 26, 521, 15, tone="ink", link=WEB + route)
    s = b.page("References", "References and image credits", "Malaysia Hardware Hacking Community")
    for i, (title, url) in enumerate(
        [
            ("Signals, sampling and control", WEB + "/resources/library/signals/"),
            ("Hardware illustrations", CONTACTS["GitHub"] + "/org-website"),
            ("MHHC identity and presentation assets", CONTACTS["GitHub"] + "/Media-Kit"),
        ]
    ):
        y = 145 + 108 * i
        s.block(48, y)
        s.mono(f"Reference {i + 1}", f"[{i + 1}]", 48, y + 26, 79, 16)
        s.text(f"Title {i + 1}", title, 136, y + 16, 772, 49, 24, bold=True)
        s.mono(f"URL {i + 1}", url, 136, y + 64, 775, 14, tone="ink")
    s = b.page("Community contact")
    s.logo("logo-horizontal", 46, 4, 329)
    s.text("Title", "Stay in touch", 48, 109, 856, 74, 48, bold=True)
    for i, (name, url) in enumerate([("Website", WEB), *CONTACTS.items()]):
        y = 201 + 51 * i
        s.block(48, y)
        s.text(f"Channel {i + 1}", name, 48, y + 14, 150, 34, 18, bold=True)
        s.mono(f"Link {i + 1}", url, 217, y + 16, 695, 14, tone="ink")
    s = b.page("Thank you")
    s.texture()
    s.text("Title", "Thank you", 48, 196, 543, 114, 70, bold=True)
    s.mono("Website", URL, 52, 337, 535, 19, tone="ink", link=WEB)
    s.logo("logo-full", 532, 76, 386)
    s = b.page("Appendix")
    s.texture()
    s.text("Title", "Appendix", 45, 247, 853, 121, 72, bold=True)
    s.mono("Index", "A", 48, 73, 347, 101, tone="ink")
    s.block(48, 389)
    s.text("Subtitle", "Measurements and supporting notes", 48, 422, 842, 72, 27)
    b.page("Blank")


def gallery(items, groups):
    rows = [
        f"""# MHHC PowerPoint slides

[HackDev BLE CTF player briefing](hackdev-ble-ctf/README.md) · [PowerPoint with speaker notes](hackdev-ble-ctf/hackdev-ble-ctf-briefing.pptx) · [Presentation PDF](hackdev-ble-ctf/hackdev-ble-ctf-briefing.pdf)

Choose a 16∶9 deck with {len(items)} named PowerPoint layouts. Open the PDF for a quick look in a browser.

| Theme | Edit in PowerPoint | View all slides | Individual files |
|---|---|---|---|
| Ink | [Dark PPTX](mhhc-slides-16x9-dark.pptx) | [Dark PDF](mhhc-slides-16x9-dark.pdf) | [Dark slides](dark/) |
| Paper | [Light PPTX](mhhc-slides-16x9-light.pptx) | [Light PDF](mhhc-slides-16x9-light.pdf) | [Light slides](light/) |

## Make a presentation

1. [Install the desktop fonts](../brand/typography/README.md) and restart PowerPoint. The files use Michroma, Archivo and Martian Mono. The decks reference the fonts without embedding them.
2. Save a copy. Use **Home → New Slide** to pick a layout. For a filled example, duplicate a slide or download one below and use **Keep Source Formatting**. Each single file has its own matching layout.
3. Replace the sample copy, including bracketed fields and any **SAMPLE DATA**. Use **Change Picture** for photos, diagrams or screenshots and update the alt text. The speaker and team pictures are equipment illustrations for you to replace.
4. Use **Chart Design → Edit Data** for the charts. Their workbooks travel with the slides. Edit tables directly, including the shaded weeks on the Gantt schedule. Use **View → Slide Master** for the fixed rules, backgrounds and branding.
5. In the complete decks, slide 2 links to each section. Select the MHHC text in the upper right to return. Individual files keep external links. After changing the order or removing pages, check the contents and links in Slide Show.

For Google Slides, choose **File → Import slides → Upload**, select either PPTX and keep the original theme. Compare text, charts, links and crops against the PDF. Google Slides font availability and import fidelity, and native PowerPoint rendering, are UNVERIFIED – needs manual check. The previews come from LibreOffice Impress, which omits text outlines. The editable Michroma titles use a bold fallback.

The [starter deck](../templates/slides/README.md) includes English, Bahasa Melayu, 简体中文 and தமிழ் samples and a Google Slides import copy. The [website stills](../posts/stills/) include phone and desktop versions. The [component illustrations](artwork/) and [board artwork](../templates/social/artwork/) come from the [MHHC parts sheet](https://github.com/Malaysia-Hardware-Hacking-Community/org-website/blob/d4fa87395eed02effa80810a64bf5bfaa7930d1f/src/assets/pictograms/parts.svg).

## Pick a layout

Select a preview for its editable one-slide PowerPoint. The text links open the full-size PNGs. Use **Download raw file** on the GitHub file page.
"""
    ]
    rows.append(" · ".join(f"[{name}](#{name.lower()})" for name in groups))
    sections = {index: name for name, index in groups.items()}
    for i, (slug, name) in enumerate(items):
        if i in sections:
            rows.extend(
                [
                    "",
                    f"### {sections[i]}",
                    "",
                    "| Layout | Dark PowerPoint | Light PowerPoint |",
                    "|---|---|---|",
                ]
            )
        png = f"previews/{slug}.png"
        cells = [f"**{i + 1:02} {name}**<br>[Dark PNG](dark/{png}) · [Light PNG](light/{png})"]
        cells.extend(
            f"[![{name}, {mode}]({mode}/{png})]({mode}/{slug}.pptx)" for mode in ("dark", "light")
        )
        rows.append("| " + " | ".join(cells) + " |")
    rows.extend(
        [
            "",
            "## Rebuild",
            "",
            "From the kit root, run `python -B scripts/build_slide_library.py`. Save personal edits separately. This command replaces both decks, single files, gallery and previews. The additional layouts and spacing are PROPOSED – needs Gabe's approval.",
            "",
        ]
    )
    (OUT / "README.md").write_text("\n".join(rows))


if __name__ == "__main__":
    for mode in ("dark", "light"):
        library = Library(mode)
        items = library.build()
        export(library.prs, [key for key, name in items], mode, OUT)
    gallery(items, library.groups)
