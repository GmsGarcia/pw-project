from django import template
from django.urls import reverse
from django.utils.safestring import mark_safe

register = template.Library()

WIDTH = 66
INNER_WIDTH = WIDTH - 2

# ----------------------------
# HEADER
# ----------------------------
@register.simple_tag
def render_header(project):
    title = project.code
    year = project.year

    title_html = f'<span class="cyan">{title}</span>'
    year_html = f'<span class="yellow">{year}</span>'

    left = f"+- {title} "
    right = f" {year} -+"

    dashes = WIDTH - len(left) - len(right)

    line = (
        "+- "
        + title_html
        + " "
        + "-" * dashes
        + " "
        + year_html
        + " -+"
    )

    return mark_safe(line)


# ----------------------------
# SPLASH
# ----------------------------
@register.simple_tag
def render_splash(project):
    splash = project.artwork
    color = project.artwork_color

    lines = splash.splitlines()
    output = []

    for line in lines:
        if line.startswith("|") and line.endswith("|"):
            inner = line[1:-1]

            output.append(
                f"|"
                f'<span style="color:{color}">{inner}</span>'
                f"|"
            )
        else:
            output.append(line)

    return mark_safe("\n".join(output))


# ----------------------------
# DESCRIPTION BOX
# ----------------------------
@register.simple_tag
def render_description(project):
    text = project.description
    project_code = project.code

    lines = text.splitlines()
    output = []

    url = reverse('project_detail', args=[project_code])

    SEE_MORE = f'<a href="{url}" class="see-more">[See More]</a>'
    see_more_len = len("[See More]")

    for i, line in enumerate(lines):

        if not line.strip():
            output.append(f"|{' ' * INNER_WIDTH}|")
            continue

        line = "  " + line

        if i == len(lines) - 1:
            max_text_width = INNER_WIDTH - see_more_len - 1

            line = line[:max_text_width]

            padding = INNER_WIDTH - len(line) - see_more_len

            output.append(f"|{line}{' ' * (padding - 2)}{SEE_MORE}  |")

        else:
            line = line[:INNER_WIDTH]
            padding = INNER_WIDTH - len(line)
            output.append(f"|{line}{' ' * padding}|")

    return mark_safe("\n".join(output))

@register.simple_tag
def render_section(number, title, text):
    lines = text.splitlines()
    output = []

    header = f'<span class="cyan">[{number}] {title}</span>'
    underline = "_" * WIDTH

    output.append(header)
    output.append(underline)
    output.append("")

    for line in lines:
        output.append(line)

    output.append("")
    return mark_safe("\n".join(output))

@register.simple_tag
def render_tech_stack(project):
    techs = project.technologies.all()

    string = " | ".join(tech.name for tech in techs)

    total_padding = INNER_WIDTH - len(string)

    left_padding = total_padding // 2
    right_padding = total_padding - left_padding

    text = (
        "|"
        + (" " * left_padding)
        + string
        + (" " * right_padding)
        + "|"
    )

    return mark_safe(text)
