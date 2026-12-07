# === Stage 51: Карточка записи ===
# Project: SailLog
def render_sailout_card(sailout):
    lines = []
    lines.append(f"Sailout: {sailout['id']}")
    lines.append(f"Yacht: {sailout['yacht']['name']} ({sailout['yacht']['length_m']})")
    lines.append(f"Route: {sailout['route']['from']} -> {sailout['route']['to']}")
    lines.append(f"Wind: {sailout['wind']['speed_kt']} kt, {sailout['wind']['direction_deg']} deg")
    lines.append(f"Date: {sailout['date']}")
    lines.append("")
    lines.append("Beats:")
    for beat in sailout['beats']:
        lines.append(f"  - {beat['type']} {beat['points']} nm @ {beat['wind_speed_kt']} kt")
    return "\n".join(lines)

def render_beat_card(beat):
    lines = []
    lines.append(f"{beat['type']} {beat['points']} nm")
    lines.append(f"Wind: {beat['wind_speed_kt']} kt, {beat['wind_direction_deg']} deg")
    return "\n".join(lines)
