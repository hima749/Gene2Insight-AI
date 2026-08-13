from pyvis.network import Network


def create_gene_network(gene, diseases, pathways, compounds):

    network = Network(
        height="650px",
        width="100%",
        bgcolor="#ffffff",
        font_color="#222222",
        directed=False
    )

    network.barnes_hut()

    gene_symbol = gene.get("symbol", "Gene")

    # Central gene
    network.add_node(
        gene_symbol,
        label=gene_symbol,
        title=f"Gene: {gene.get('name', gene_symbol)}",
        shape="dot",
        size=35,
        group="gene"
    )

    # -------------------------
    # Disease nodes
    # -------------------------

    for disease in diseases[:5]:

        disease_id = disease.get("id")
        disease_name = disease.get("name", "Unknown Disease")
        score = disease.get("score", 0)

        network.add_node(
            disease_id,
            label=disease_name,
            title=(
                f"Disease: {disease_name}<br>"
                f"Association Score: {score}"
            ),
            shape="dot",
            size=24,
            group="disease"
        )

        network.add_edge(
            gene_symbol,
            disease_id,
            title=f"Association score: {score}"
        )

    # -------------------------
    # Pathway nodes
    # -------------------------

    for pathway in pathways[:5]:

        pathway_id = pathway.get("id")
        pathway_name = pathway.get("name", "Unknown Pathway")

        network.add_node(
            pathway_id,
            label=pathway_name,
            title=f"Reactome Pathway: {pathway_name}",
            shape="dot",
            size=22,
            group="pathway"
        )

        network.add_edge(
            gene_symbol,
            pathway_id,
            title="Biological pathway"
        )

    # -------------------------
    # Compound nodes
    # -------------------------

    for compound in compounds[:5]:

        molecule_id = compound.get("molecule_id")

        activity_type = compound.get(
            "activity_type",
            "N/A"
        )

        value = compound.get(
            "value",
            "N/A"
        )

        units = compound.get(
            "units",
            ""
        )

        network.add_node(
            molecule_id,
            label=molecule_id,
            title=(
                f"ChEMBL Compound: {molecule_id}<br>"
                f"Activity: {activity_type}<br>"
                f"Value: {value} {units}"
            ),
            shape="dot",
            size=20,
            group="compound"
        )

        network.add_edge(
            gene_symbol,
            molecule_id,
            title=f"{activity_type}: {value} {units}"
        )

    # -------------------------
    # Network settings
    # -------------------------

    network.set_options(
        """
        {
          "interaction": {
            "hover": true,
            "navigationButtons": true,
            "keyboard": true
          },
          "physics": {
            "enabled": true,
            "barnesHut": {
              "gravitationalConstant": -8000,
              "springLength": 180,
              "springConstant": 0.04
            },
            "stabilization": {
              "iterations": 150
            }
          }
        }
        """
    )

    return network.generate_html()