# === Stage 81: Система плагинов ===
# Project: SailLog
import uuid


class SailLogPlugin:
    def __init__(self, name, description, handler):
        self.id = uuid.uuid4().hex[:8]
        self.name = name
        self.description = description
        self.handler = handler

    def __repr__(self):
        return f"<SailLogPlugin {self.name!r} id={self.id}>"


PLUGIN_REGISTRY = {}


def register_plugin(plugin: SailLogPlugin):
    PLUGIN_REGISTRY[plugin.name] = plugin
    return plugin


def get_plugin(name):
    return PLUGIN_REGISTRY.get(name)


def list_plugins():
    return list(PLUGIN_REGISTRY.values())


@register_plugin
def wind_summary_extension(name="wind_summary",
                           description="Summarizes the average wind of a sail"):
    def handler(sail):
        if not sail.wind:
            return None
        points = sail.wind.get_points()
        if not points:
            return None
        return sum(p for p in points) / len(points)

    return handler


@register_plugin
def crew_count_extension(name="crew_count",
                         description="Reports the number of crew members"):
    def handler(sail):
        return len(sail.crew)

    return handler


@register_plugin
def route_distance_extension(name="route_distance",
                             description="Estimates the distance of a route"):
    def handler(sail):
        return sail.route.get_distance()

    return handler


def apply_plugin(sail, plugin_name):
    plugin = get_plugin(plugin_name)
    if plugin is None:
        raise KeyError(f"Plugin {plugin_name!r} is not registered")
    return plugin.handler(sail)


def report_with_plugins(sail):
    lines = [f"Sail {sail.id} on {sail.yacht}"]
    lines.append(f"  Route : {sail.route}")
    lines.append(f"  Wind  : {sail.wind}")
    lines.append(f"  Date  : {sail.date}")
    for name in list_plugins():
        try:
            lines.append(f"  [{name}] {apply_plugin(sail, name)}")
        except Exception:
            lines.append(f"  [{name}] (skipped)")
    return "\n".join(lines)
