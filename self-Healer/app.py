from fastapi import FastAPI
from pydantic import BaseModel

from healer.parser import extract_candidates
from healer.scorer import filter_top_candidates
from healer.csv_manager import save_healed_locator

app = FastAPI()


# ==========================
# REQUEST MODEL
# ==========================
class HealRequest(BaseModel):

    element_name: str

    action: str

    old_locator: str

    locator_type: str

    old_element_data: dict

    current_dom: str


# ==========================
# ROOT ENDPOINT
# ==========================
@app.get("/")
def home():

    return "Lazarus Healer Running"


# ==========================
# HEAL ENDPOINT
# ==========================
@app.post("/heal")
def heal_element(request: HealRequest):

    print(
        "\n========================================"
    )

    print(
        "         HEAL REQUEST RECEIVED"
    )

    print(
        "========================================\n"
    )

    print(
        f"ORIGINAL LOCATOR TYPE : "
        f"{request.locator_type}"
    )

    # ==========================
    # EXTRACT CANDIDATES
    # ==========================
    candidates = extract_candidates(
        request.current_dom
    )

    # ==========================
    # FILTER TOP MATCHES
    # ==========================
    top_candidates = filter_top_candidates(

        request.old_element_data,

        candidates
    )

    # ==========================
    # BEST MATCH
    # ==========================
    best_candidate = top_candidates[0]

    # ==========================
    # FIND SAME LOCATOR TYPE
    # ==========================
    locator_type = request.locator_type

    if locator_type == "id":

        if best_candidate.get("id"):

            locator_value = best_candidate["id"]

        else:

            locator_type = "xpath"

            locator_value = best_candidate["xpath"]


    elif locator_type == "name":

        if best_candidate.get("name"):

            locator_value = best_candidate["name"]

        else:

            locator_type = "xpath"

            locator_value = best_candidate["xpath"]


    elif locator_type == "css":

        if best_candidate.get("class"):

            locator_value = (
                "." +
                best_candidate["class"]
                .replace(" ", ".")
            )

        else:

            locator_type = "xpath"

            locator_value = best_candidate["xpath"]


    else:

        locator_type = "xpath"

        locator_value = best_candidate["xpath"]

    # ==========================
    # PRINT FINAL RESULT
    # ==========================
    print(
        "\n========== FINAL HEAL RESULT ==========\n"
    )

    print(
        f"LOCATOR TYPE : "
        f"{locator_type}"
    )

    print(
        f"\nLOCATOR VALUE : "
        f"{locator_value}"
    )

    print(
        f"\nMATCH SCORE : "
        f"{best_candidate['score']}"
    )

    print(
        "\n=======================================\n"
    )

    # ==========================
    # SAVE TO CSV
    # ==========================
    save_healed_locator(

        request.element_name,

        request.action,

        request.old_locator,

        locator_value,

        best_candidate["score"],

        # "HEALED"
    )

    # ==========================
    # RETURN
    # ==========================
    return locator_value