def format_context(context):

    if not context:
        return "No HR context available."

    if isinstance(context, str):
        return context

    lines = []

    for key, value in context.items():

        title = key.replace("_", " ").title()

        if isinstance(value, list):

            lines.append(f"{title}:")

            for item in value:
                lines.append(f"- {item}")

        else:
            lines.append(f"{title}: {value}")

    return "\n".join(lines)