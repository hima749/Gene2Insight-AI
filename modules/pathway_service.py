import requests


def get_pathways(entrez_id):
    url = (
        f"https://reactome.org/ContentService/data/"
        f"mapping/NCBI Gene/{entrez_id}/pathways"
    )

    try:
        response = requests.get(
            url,
            headers={"Accept": "application/json"},
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        pathways = []

        for pathway in data:
            if pathway.get("speciesName") == "Homo sapiens":

                pathways.append({
                    "id": pathway.get("stId", "N/A"),
                    "name": pathway.get(
                        "displayName",
                        "Unknown pathway"
                    )
                })

        # Remove duplicates
        unique_pathways = []

        seen = set()

        for pathway in pathways:
            if pathway["id"] not in seen:
                seen.add(pathway["id"])
                unique_pathways.append(pathway)

        return unique_pathways[:10], None

    except requests.exceptions.Timeout:
        return [], "Reactome request timed out."

    except requests.exceptions.ConnectionError:
        return [], "Could not connect to Reactome."

    except requests.exceptions.RequestException as error:
        return [], f"Reactome request failed: {error}"

    except Exception as error:
        return [], f"Unexpected pathway error: {error}"