"""Native, editable tables and charts for the MHHC sample deck."""

from pptx.chart.axis import ValueAxis
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import (
    XL_CHART_TYPE,
    XL_LABEL_POSITION,
    XL_MARKER_STYLE,
    XL_TICK_MARK,
)
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Pt

_AREA = tuple(map(Pt, (48, 152, 864, 314)))
_PLAN = {"Kits": 240, "Venue": 180, "Refreshments": 120, "Printing": 60}
_ACTUAL = (228, 180, 132, 48)
_TASKS = {
    "Book venue": (1, 2),
    "Confirm mentors": (2, 3),
    "Open registration": (3, 6),
    "Order parts": (4, 5),
    "Assemble and test kits": (6, 7),
    "Run workshop": (8, 8),
}

# Column widths in points and the rows, including the header.
_TABLES = {
    "data-table": (
        (304, 140, 128, 128, 164),
        (
            ("Workshop", "Registered", "Present", "Absent", "Attendance"),
            ("Soldering", "24", "21", "3", "87.5%"),
            ("Microcontrollers", "18", "15", "3", "83.3%"),
            ("Sensors", "12", "11", "1", "91.7%"),
            ("Open lab", "16", "13", "3", "81.3%"),
            ("Total", "70", "60", "10", "85.7%"),
        ),
    ),
    "comparison-table": (
        (186, 226, 226, 226),
        (
            ("Format", "Guided lab", "Pair build", "Open lab"),
            ("Duration", "60 min", "90 min", "120 min"),
            ("Seats", "12", "16", "20"),
            ("Experience", "Beginner", "Some practice", "Any level"),
            ("Equipment", "Shared kits", "One kit per pair", "Bring a project"),
            ("Support", "Live walkthrough", "Mentor check-ins", "Drop-in help"),
        ),
    ),
    "bill-of-materials": (
        (328, 136, 200, 200),
        (
            ("Part", "Quantity", "Unit cost (RM)", "Subtotal (RM)"),
            ("Controller board", "12", "12.00", "144.00"),
            ("Breadboard", "12", "4.00", "48.00"),
            ("LED", "24", "0.50", "12.00"),
            ("Jumper wire set", "12", "3.00", "36.00"),
            ("Total", "", "", "240.00"),
        ),
    ),
    "budget": (
        (300, 188, 188, 188),
        (
            ("Expense", "Planned (RM)", "Actual (RM)", "Variance (RM)"),
            *(
                (item, str(plan), str(cost), f"{cost - plan:+d}" if cost != plan else "0")
                for (item, plan), cost in zip(_PLAN.items(), _ACTUAL, strict=True)
            ),
            (
                "Total",
                str(sum(_PLAN.values())),
                str(sum(_ACTUAL)),
                f"{sum(_ACTUAL) - sum(_PLAN.values()):+d}",
            ),
        ),
    ),
    "risk-register": (
        (200, 125, 105, 304, 130),
        (
            ("Risk", "Likelihood", "Impact", "Response", "Owner"),
            ("Late parts", "Medium", "High", "Reserve spare kits", "Logistics"),
            ("Venue change", "Low", "High", "Hold a second room", "Host"),
            ("Mentor absence", "Medium", "Medium", "Line up a substitute", "Lead mentor"),
            ("Poor Wi-Fi", "High", "Medium", "Bring offline lab files", "AV lead"),
            ("Empty seats", "Medium", "Low", "Invite the waiting list", "Registration"),
        ),
    ),
}
_CHARTS = {
    "column-chart": (
        XL_CHART_TYPE.COLUMN_CLUSTERED,
        "Participants",
        ("Jan", "Feb", "Mar", "Apr", "May", "Jun"),
        (36, 48, 42, 54, 66, 60),
    ),
    "bar-chart": (
        XL_CHART_TYPE.BAR_CLUSTERED,
        "Votes",
        ("PCB layout", "Diagnostics", "Sensors", "Soldering", "Boards"),
        (6, 10, 14, 18, 22),
    ),
    "line-chart": (
        XL_CHART_TYPE.LINE_MARKERS,
        "Registrations",
        tuple(range(1, 9)),
        (4, 12, 19, 32, 41, 55, 64, 70),
    ),
    "doughnut-chart": (XL_CHART_TYPE.DOUGHNUT, "Planned spend (RM)", tuple(_PLAN), tuple(_PLAN.values())),
    "scatter-plot": (
        XL_CHART_TYPE.XY_SCATTER,
        "Participants",
        (30, 45, 55, 60, 60, 75, 80, 90, 100, 105, 120),
        (9, 12, 8, 16, 13, 18, 14, 22, 16, 20, 21),
    ),
}
DATA_KEYS = (*_TABLES, *_CHARTS, "gantt-chart")


def _font(font, color, size, mono=False, bold=False):
    font.name = "Martian Mono" if mono else "Archivo"
    font.size, font.bold = Pt(size), bold
    font.color.rgb = RGBColor.from_string(color)


def _fill(fill, color):
    fill.solid()
    fill.fore_color.rgb = RGBColor.from_string(color)


def _table(slide, key, colors):
    gantt = key == "gantt-chart"
    if gantt:
        widths = (256,) + (76,) * 8
        rows = [("Task", *(f"W{i}" for i in range(1, 9)))]
        rows.extend((task,) + ("",) * 8 for task in _TASKS)
    else:
        widths, rows = _TABLES[key]
    shape = slide.shapes.add_table(len(rows), len(widths), *_AREA)
    table = shape.table
    table.horz_banding = False
    totals = rows[-1][0] == "Total"
    if gantt:
        shape._element.nvGraphicFramePr.cNvPr.set(
            "descr",
            ". ".join(
                f"{task}, weeks {start}–{end}" if start != end else f"{task}, week {start}"
                for task, (start, end) in _TASKS.items()
            ),
        )
    for col, width in enumerate(widths):
        table.columns[col].width = Pt(width)
        for row, values in enumerate(rows):
            cell = table.cell(row, col)
            total = totals and row == len(rows) - 1
            cell.text = text = values[col]
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = cell.margin_right = Pt(12)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            if col and totals:
                p.alignment = PP_ALIGN.RIGHT
            elif col and gantt:
                p.alignment = PP_ALIGN.CENTER
            mono = bool(text and (text[0].isdigit() or text[0] in "+-" or (gantt and col)))
            size = 15 if mono else (16 if not row else 18)
            _font(p.font, colors["ink" if row else "paper"], size, mono, not row or total or not col)
            bg = "ink" if not row else ("soft" if total else "paper")
            if gantt and row and col:
                start, end = _TASKS[values[0]]
                bg = "ink" if start <= col <= end else "soft"
            _fill(cell.fill, colors[bg])
            # Specify each border to avoid the host's default blue Office table theme.
            props = cell._tc.get_or_add_tcPr()
            for idx, side in enumerate("LRTB"):
                line, weight = "<a:noFill/>", 0
                if gantt and row and col:
                    line, weight = f'<a:solidFill><a:srgbClr val="{colors["paper"]}"/></a:solidFill>', 2
                elif side == "B" and row:
                    line, weight = f'<a:solidFill><a:srgbClr val="{colors["rule"]}"/></a:solidFill>', 0.75
                props.insert(
                    idx, parse_xml(f'<a:ln{side} {nsdecls("a")} w="{Pt(weight)}">{line}</a:ln{side}>')
                )


def _chart(slide, key, colors):
    kind, series_name, categories, values = _CHARTS[key]
    if key == "scatter-plot":
        data = XyChartData()
        series = data.add_series(series_name)
        for x, y in zip(categories, values, strict=True):
            series.add_data_point(x, y)
    else:
        data = CategoryChartData()
        data.categories = categories
        data.add_series(series_name, values)
    frame = slide.shapes.add_chart(kind, *_AREA, data)
    frame._element.nvGraphicFramePr.cNvPr.set(
        "descr",
        f"{series_name}. "
        + ", ".join(f"{label} ({value})" for label, value in zip(categories, values, strict=True)),
    )
    chart = frame.chart
    _font(chart.font, colors["ink"], 15)
    # python-pptx emits signed IDs for some charts. OOXML requires unsigned axis IDs.
    for axis in chart._chartSpace.xpath(".//c:axId | .//c:crossAx"):
        axis.set("val", axis.get("val").lstrip("-"))
    for title in chart._chartSpace.xpath("c:chart/c:autoTitleDeleted"):
        title.set("val", "1")
    chart._chartSpace.xpath("c:txPr")[0].addprevious(
        parse_xml(f"<c:spPr {nsdecls('c', 'a')}><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>")
    )
    plot, series = chart.plots[0], chart.series[0]
    if key == "doughnut-chart":
        _font(chart.legend.font, colors["ink"], 20)
        labels = plot.data_labels
        labels.show_percentage = True
        labels.number_format = "0%"
        labels.position = XL_LABEL_POSITION.CENTER
        _font(labels.font, colors["ink"], 16, True)
        for point, tone in zip(series.points, ("ink", "dim", "rule", "soft"), strict=True):
            _fill(point.format.fill, colors[tone])
            point.format.line.color.rgb = RGBColor.from_string(colors["paper"])
            point.format.line.width = Pt(2)
            color = colors["paper" if tone in ("ink", "dim") else "ink"]
            _font(point.data_label.font, color, 16, True, True)
        # A per-slice font creates local showVal defaults that override the plot.
        for flag in chart._chartSpace.xpath(".//c:ser//c:showVal"):
            flag.set("val", "0")
        for flag in chart._chartSpace.xpath(".//c:ser//c:showPercent"):
            flag.set("val", "1")
        return
    chart.has_legend = False
    plot.vary_by_categories = False
    for axis in (chart.value_axis, chart.category_axis):
        axis.major_tick_mark = axis.minor_tick_mark = XL_TICK_MARK.NONE
        axis.format.line.fill.background()
        mono = isinstance(axis, ValueAxis) or key == "line-chart"
        axis.tick_labels.number_format = "0" if mono else "General"
        _font(axis.tick_labels.font, colors["dim" if mono else "ink"], 13 if mono else 16, mono)
    y = chart.value_axis
    y.minimum_scale = 0
    if key in ("column-chart", "bar-chart"):
        y.has_major_gridlines = False
        y.visible = False
        _fill(series.format.fill, colors["ink"])
        series.format.line.fill.background()
        plot.gap_width = 70
        plot.has_data_labels = True
        labels = plot.data_labels
        labels.show_value = True
        labels.number_format = "0"
        labels.position = XL_LABEL_POSITION.INSIDE_END
        _font(labels.font, colors["paper"], 17, True)
    else:
        y.has_major_gridlines = True
        y.major_gridlines.format.line.color.rgb = RGBColor.from_string(colors["rule"])
        y.major_gridlines.format.line.width = Pt(0.6)
        series.marker.style, series.marker.size = XL_MARKER_STYLE.CIRCLE, 12
        _fill(series.marker.format.fill, colors["ink"])
        series.marker.format.line.fill.background()
        if key == "line-chart":
            series.smooth = False
            series.format.line.color.rgb = RGBColor.from_string(colors["ink"])
            series.format.line.width = Pt(3)
        else:
            series.format.line.fill.background()
            chart.category_axis.minimum_scale = 0


def populate(slide, key, colors):
    """Insert editable data within the common content area of a 960×540 pt slide."""
    if key in _CHARTS:
        _chart(slide, key, colors)
    else:
        _table(slide, key, colors)
