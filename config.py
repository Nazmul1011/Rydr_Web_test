# config.py
"""
Configuration file for automated web testing.

 To test a different site:
- Change BASE_URL
- Adjust BUTTON_TEXTS, FOOTER_LINKS, FAQ_XPATH, etc., as needed
"""

#  Base website URL (used across all scripts)
BASE_URL = "https://rydr-web.miicon.net"

#  Button texts to test in click.py
BUTTON_TEXTS = [
    "Join Now",
    "Learn More",
    "Book a Ride",
    "Know More"
]

#  Footer link texts to test in footer.py
FOOTER_LINKS = [
    "About us",
    "Join now",
    "Business",
    "How it works",
    "Terms & Conditions",
    "Trust & Safety",
    "Privacy Policy",
    "Sign up to drive",
    "New driver guide",
    "Earnings",
    "Rydr Rewards",
    "Help centre",
    "Contact us",
    "Report",
    "Lost or Found"
]

#  FAQ Accordion XPaths for dropdown.py
FAQ_CONTAINER_XPATH = "//div[contains(@class, 'MuiAccordion-root')]"
FAQ_HEADER_XPATH = ".//div[contains(@class, 'MuiAccordionSummary-root')]"

#  Screen sizes for responsiveness testing (width, height)
RESPONSIVE_VIEWPORTS = {
    "Desktop": (1920, 1080),
    "Tablet": (768, 1024),
    "Mobile": (375, 812)
}
