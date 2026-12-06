# === Stage 49: HTML-отчёт ===
# Project: SailLog
def escape(text):
    if text is None:
        return ""
    text = str(text)
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    text = text.replace(">", "&gt;")
    text = text.replace('"', "&quot;")
    return text


def escape_attr(text):
    if text is None:
        return ""
    text = str(text)
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    text = text.replace(">", "&gt;")
    text = text.replace('"', "&quot;")
    text = text.replace("'", "&#39;")
    return text


def saillog_to_html(sailings, legs=None):
    legs = legs or []
    lines = []
    lines.append("<!DOCTYPE html>")
    lines.append("<html lang='en'>")
    lines.append("<head><meta charset='utf-8'>")
    lines.append("<title>SailLog Report</title></head>")
    lines.append("<body>")
    lines.append("<h1>SailLog Report</h1>")
    lines.append("<h2>Sailings</h2>")
    lines.append("<table border='1' cellpadding='4' cellspacing='0'>")
    lines.append("<tr><th>Boat</th><th>Route</th><th>Wind</th><th>Date</th></tr>")
    for s in sailings:
        lines.append(
            "<tr>"
            "<td>" + escape_attr(getattr(s, "boat", "")) + "</td>"
            "<td>" + escape_attr(getattr(s, "route", "")) + "</td>"
            "<td>" + escape_attr(getattr(s, "wind", "")) + "</td>"
            "<td>" + escape_attr(getattr(s, "date", "")) + "</td>"
            "</tr>"
        )
    lines.append("</table>")
    lines.append("<h2>Legs</h2>")
    if not legs:
        lines.append("<p>No legs recorded.</p>")
    lines.append("<table border='1' cellpadding='4' cellspacing='0'>")
    lines.append("<tr><th>Sailing</th><th>Leg</th></tr>")
    for s in sailings:
        for l in legs:
            if getattr(l, "sailing", None) is s:
                lines.append(
                    "<tr>"
                    "<td>" + escape_attr(getattr(s, "boat", "")) + "</td>"
                    "<td>" + escape_attr(getattr(l, "name", "")) + "</td>"
                    "</tr>"
                )
    lines.append("</table>")
    lines.append("</body>")
    lines.append("</html>")
    return "\n".join(lines)
