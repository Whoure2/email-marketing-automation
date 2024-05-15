
import re

def validate_email(email):
    """Simple regex for email validation."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def format_template(template, context):
    """Replaces placeholders in the template with context values."""
    for key, value in context.items():
        template = template.replace(f"{{{{{key}}}}}", str(value))
    return template
