import requests


def get_gene_info(gene_symbol):
    url = "https://mygene.info/v3/query"

    params = {
        "q": f"symbol:{gene_symbol}",
        "species": "human",
        "fields": "symbol,name,entrezgene,ensembl.gene,genomic_pos,chromosome,map_location,summary,alias",
        "size": 1
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        hits = data.get("hits", [])

        if not hits:
            return None, f"No human gene found for '{gene_symbol}'."

        gene = hits[0]

        # -------------------------
        # Extract Ensembl ID
        # -------------------------

        ensembl_data = gene.get("ensembl", {})
        ensembl_id = "N/A"

        if isinstance(ensembl_data, dict):
            ensembl_id = ensembl_data.get("gene", "N/A")

        elif isinstance(ensembl_data, list) and ensembl_data:
            ensembl_id = ensembl_data[0].get("gene", "N/A")


        # -------------------------
        # Extract Chromosome
        # -------------------------

        chromosome = gene.get("chromosome")

        if not chromosome:
            genomic_pos = gene.get("genomic_pos", {})

            if isinstance(genomic_pos, dict):
                chromosome = genomic_pos.get("chr", "N/A")

            elif isinstance(genomic_pos, list) and genomic_pos:
                chromosome = genomic_pos[0].get("chr", "N/A")

            else:
                chromosome = "N/A"


        # -------------------------
        # Prepare Gene Information
        # -------------------------

        gene_info = {
            "symbol": gene.get("symbol", "N/A"),
            "name": gene.get("name", "N/A"),
            "entrez_id": gene.get("entrezgene", "N/A"),
            "ensembl_id": ensembl_id,
            "chromosome": chromosome,
            "location": gene.get("map_location", "N/A"),
            "summary": gene.get(
                "summary",
                "No biological summary available."
            ),
            "aliases": gene.get("alias", [])
        }

        return gene_info, None


    except requests.exceptions.Timeout:
        return None, "The gene database request timed out."

    except requests.exceptions.ConnectionError:
        return None, "Could not connect to the gene database."

    except requests.exceptions.HTTPError as error:
        return None, f"Gene database HTTP error: {error}"

    except requests.exceptions.RequestException as error:
        return None, f"Gene database request failed: {error}"

    except Exception as error:
        return None, f"Unexpected error: {error}"