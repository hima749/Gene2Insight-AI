import requests


def get_disease_associations(ensembl_id):
    url = "https://api.platform.opentargets.org/api/v4/graphql"

    query = """
    query GeneDiseases($ensemblId: String!) {
      target(ensemblId: $ensemblId) {
        associatedDiseases(page: {index: 0, size: 10}) {
          rows {
            disease {
              id
              name
            }
            score
          }
        }
      }
    }
    """

    variables = {
        "ensemblId": ensembl_id
    }

    try:
        response = requests.post(
            url,
            json={
                "query": query,
                "variables": variables
            },
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        # Catch GraphQL errors
        if data.get("errors"):
            return [], data["errors"][0].get(
                "message",
                "Open Targets returned an error."
            )

        target = data.get("data", {}).get("target")

        if not target:
            return [], "Target not found in Open Targets."

        rows = target.get(
            "associatedDiseases", {}
        ).get("rows", [])

        diseases = []

        for row in rows:
            disease = row.get("disease", {})

            diseases.append({
                "id": disease.get("id", "N/A"),
                "name": disease.get("name", "Unknown"),
                "score": round(row.get("score", 0), 3)
            })

        return diseases, None

    except requests.exceptions.Timeout:
        return [], "Open Targets request timed out."

    except requests.exceptions.ConnectionError:
        return [], "Could not connect to Open Targets."

    except requests.exceptions.RequestException as error:
        return [], f"Open Targets request failed: {error}"

    except Exception as error:
        return [], f"Unexpected error: {error}"