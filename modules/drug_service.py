import requests


BASE_URL = "https://www.ebi.ac.uk/chembl/api/data"


# Find the ChEMBL target for a gene
def get_chembl_target(gene_symbol):

    url = f"{BASE_URL}/target/search.json"

    params = {
        "q": gene_symbol,
        "limit": 20
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        targets = data.get("targets", [])

        for target in targets:

            organism = target.get("organism", "")
            target_type = target.get("target_type", "")

            if (
                organism == "Homo sapiens"
                and target_type == "SINGLE PROTEIN"
            ):
                return {
                    "chembl_id": target.get("target_chembl_id"),
                    "name": target.get("pref_name", "N/A"),
                    "type": target_type,
                    "organism": organism
                }, None

        return None, (
            f"No suitable human ChEMBL target found for {gene_symbol}."
        )

    except requests.exceptions.Timeout:
        return None, "ChEMBL request timed out."

    except requests.exceptions.ConnectionError:
        return None, "Could not connect to ChEMBL."

    except requests.exceptions.RequestException as error:
        return None, f"ChEMBL request failed: {error}"

    except Exception as error:
        return None, f"Unexpected ChEMBL error: {error}"


# Retrieve bioactivity compounds for the ChEMBL target
def get_target_compounds(target_chembl_id):

    url = f"{BASE_URL}/activity.json"

    params = {
        "target_chembl_id": target_chembl_id,
        "limit": 20
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        activities = data.get("activities", [])

        compounds = []
        seen = set()

        for activity in activities:

            molecule_id = activity.get("molecule_chembl_id")

            if not molecule_id:
                continue

            if molecule_id in seen:
                continue

            seen.add(molecule_id)

            compounds.append({
                "molecule_id": molecule_id,
                "activity_type": activity.get(
                    "standard_type",
                    "N/A"
                ),
                "value": activity.get(
                    "standard_value",
                    "N/A"
                ),
                "units": activity.get(
                    "standard_units",
                    "N/A"
                ),
                "assay": activity.get(
                    "assay_description",
                    "N/A"
                )
            })

        return compounds[:10], None

    except requests.exceptions.Timeout:
        return [], "ChEMBL activity request timed out."

    except requests.exceptions.ConnectionError:
        return [], "Could not connect to ChEMBL."

    except requests.exceptions.RequestException as error:
        return [], f"ChEMBL activity request failed: {error}"

    except Exception as error:
        return [], f"Unexpected ChEMBL activity error: {error}"