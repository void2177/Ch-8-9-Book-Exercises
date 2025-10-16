"""In Python regular expressions (via the re module), special characters are symbols
 that have a specific meaning or function beyond their literal value.
 Here’s a breakdown of the most common ones, grouped by category:





 Here’s a simple Python regular expression that matches a 10-digit phone number with hyphens, like 123-456-7890:
import re

pattern = r'^\d{3}-\d{3}-\d{4}$'

Here’s a clean and practical Python regular expression
that matches a street address consisting of:
import re

pattern = r'^\d+\s+[A-Za-z]+(?:\s+[A-Za-z]+)*\s+(?:ST|AVE)$'

import re

pattern = r'^(Mr|Mrs|Ms|Dr|Prof)\.?\s([A-Z][a-z]+(?:-[A-Z][a-z]+)?(?:\s[A-Z][a-z]+(?:-[A-Z][a-z]+)?)*)$'

# Example matches
names = [
    "Mr John Smith",
    "Mrs Mary-Jane Doe",
    "Dr Alice Johnson-Smith",
    "Ms Anna-Marie Lee"
]

for name in names:
    if re.match(pattern, name):
        print(f"Matched: {name}")
    else:
        print(f"Not matched: {name}")
"""