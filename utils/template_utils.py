from jinja2 import Environment


def render_ip_html(ip, timestamp):
    env = Environment()
    tmpl = env.from_string("<p>IP: {{ ip }} | Time: {{ ts }}</p>")
    return tmpl.render(ip=ip, ts=timestamp)
