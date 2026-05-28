from bs4 import BeautifulSoup


# ==========================
# GENERATE SMART LOCATOR
# ==========================
def generate_locator(element):

    # ==========================
    # PRIORITY 1 → ID
    # ==========================
    if element.get("id"):

        return {

            "locator_type": "xpath",

            "locator_value":
                f'//*[@id="{element.get("id")}"]'
        }

    # ==========================
    # PRIORITY 2 → NAME
    # ==========================
    if element.get("name"):

        return {

            "locator_type": "name",

            "locator_value":
                element.get("name")
        }

    # ==========================
    # PRIORITY 3 → CLASS
    # ==========================
    classes = element.get("class")

    if classes:

        return {

            "locator_type": "css",

            "locator_value":
                "." + ".".join(classes)
        }

    # ==========================
    # FALLBACK → XPATH
    # ==========================
    return {

        "locator_type": "xpath",

        "locator_value":
            f"//{element.name}"
    }


# ==========================
# EXTRACT CANDIDATES
# ==========================
def extract_candidates(dom):

    soup = BeautifulSoup(
        dom,
        "lxml"
    )

    candidates = []

    for element in soup.find_all():

        candidate = {

            "tag":
                element.name,

            "text":
                element.get_text(
                    strip=True
                ),

            "id":
                element.get("id"),

            "class":
                " ".join(
                    element.get(
                        "class",
                        []
                    )
                ),

            "name":
                element.get("name"),

            "type":
                element.get("type"),

            "placeholder":
                element.get("placeholder"),

            # ==========================
            # SMART LOCATOR
            # ==========================
            "locator":
                generate_locator(element)
        }

        candidates.append(candidate)

    return candidates