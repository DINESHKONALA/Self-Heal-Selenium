import csv
import os


CSV_FILE = "data/healed_locators.csv"


def save_healed_locator(

        element_name,

        action=None,

        old_locator=None,

        new_locator=None,

        confidence=None,

        status=None
):

    file_exists = os.path.isfile(
        CSV_FILE
    )

    with open(

            CSV_FILE,

            mode="a",

            newline="",

            encoding="utf-8"

    ) as file:

        writer = csv.writer(file)

        # ==========================
        # HEADER
        # ==========================
        if not file_exists:

            writer.writerow([

                "element_name",

                "action",

                "old_locator",

                "new_locator",

                "confidence",

                "status"
            ])

        # ==========================
        # SAVE DATA
        # ==========================
        writer.writerow([

            element_name,

            action,

            old_locator,

            new_locator,

            confidence,

            status
        ])

    print(
        "\nHEALED LOCATOR SAVED TO CSV\n"
    )