import streamlit as st
import streamlit.components.v1 as components

from modules.gene_service import get_gene_info
from modules.disease_service import get_disease_associations
from modules.pathway_service import get_pathways
from modules.drug_service import get_chembl_target, get_target_compounds
from modules.ai_service import generate_ai_insight
from modules.visualization_service import create_gene_network


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Gene2Insight AI",
    page_icon="🧬",
    layout="wide"
)


# --------------------------------------------------
# Session State
# --------------------------------------------------

if "gene" not in st.session_state:
    st.session_state.gene = None

if "diseases" not in st.session_state:
    st.session_state.diseases = []

if "pathways" not in st.session_state:
    st.session_state.pathways = []

if "compounds" not in st.session_state:
    st.session_state.compounds = []

if "chembl_target" not in st.session_state:
    st.session_state.chembl_target = None

if "ai_insight" not in st.session_state:
    st.session_state.ai_insight = None


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("🧬 Gene2Insight AI")

st.subheader(
    "AI-Powered Gene–Disease–Drug Research Intelligence"
)

st.write(
    "Explore gene functions, disease associations, biological pathways, "
    "and therapeutic insights from a single platform."
)

st.divider()


# --------------------------------------------------
# Gene Search
# --------------------------------------------------

st.header("🔎 Explore a Gene")

gene_symbol = st.text_input(
    "Enter a human gene symbol",
    placeholder="Example: BRCA1, TP53, EGFR"
)


# --------------------------------------------------
# Analyze Gene
# --------------------------------------------------

if st.button("Analyze Gene", type="primary"):

    if not gene_symbol.strip():

        st.warning("Please enter a gene symbol.")

    else:

        gene_symbol = gene_symbol.strip().upper()

        # Clear previous results
        st.session_state.gene = None
        st.session_state.diseases = []
        st.session_state.pathways = []
        st.session_state.compounds = []
        st.session_state.chembl_target = None
        st.session_state.ai_insight = None

        # --------------------------
        # Gene Information
        # --------------------------

        with st.spinner(
            f"Retrieving information for {gene_symbol}..."
        ):

            gene, gene_error = get_gene_info(
                gene_symbol
            )

        if gene is None:

            st.error(gene_error)

        else:

            st.session_state.gene = gene

            # --------------------------
            # Disease Associations
            # --------------------------

            ensembl_id = gene.get("ensembl_id")

            if ensembl_id and ensembl_id != "N/A":

                with st.spinner(
                    "Retrieving disease associations..."
                ):

                    diseases, disease_error = (
                        get_disease_associations(
                            ensembl_id
                        )
                    )

                if not disease_error:
                    st.session_state.diseases = diseases

            # --------------------------
            # Biological Pathways
            # --------------------------

            with st.spinner(
                "Retrieving biological pathways..."
            ):

                pathways, pathway_error = get_pathways(
                    gene["entrez_id"]
                )

            if not pathway_error:
                st.session_state.pathways = pathways

            # --------------------------
            # ChEMBL Target
            # --------------------------

            with st.spinner(
                "Searching ChEMBL bioactivity data..."
            ):

                chembl_target, target_error = (
                    get_chembl_target(
                        gene["symbol"]
                    )
                )

            if not target_error and chembl_target:

                st.session_state.chembl_target = (
                    chembl_target
                )

                compounds, compound_error = (
                    get_target_compounds(
                        chembl_target["chembl_id"]
                    )
                )

                if not compound_error:
                    st.session_state.compounds = compounds


# --------------------------------------------------
# Display Results
# --------------------------------------------------

gene = st.session_state.gene


if gene:

    st.success(
        f"Gene information found for {gene['symbol']}"
    )

    # ==================================================
    # Gene Overview
    # ==================================================

    st.header("🧬 Gene Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Gene Symbol",
            gene.get("symbol", "N/A")
        )

    with col2:
        st.metric(
            "NCBI Gene ID",
            gene.get("entrez_id", "N/A")
        )

    with col3:
        st.metric(
            "Chromosome",
            gene.get("chromosome", "N/A")
        )

    st.write(
        f"**Official Name:** "
        f"{gene.get('name', 'N/A')}"
    )

    st.write(
        f"**Cytogenetic Location:** "
        f"{gene.get('location', 'N/A')}"
    )

    st.divider()


    # ==================================================
    # Biological Function
    # ==================================================

    st.subheader("🧬 Biological Function")

    st.write(
        gene.get(
            "summary",
            "No biological function description available."
        )
    )


    # ==================================================
    # Gene Aliases
    # ==================================================

    aliases = gene.get("aliases")

    if aliases:

        st.subheader("🏷️ Gene Aliases")

        if isinstance(aliases, list):
            st.write(", ".join(aliases))

        else:
            st.write(aliases)


    # ==================================================
    # Disease Associations
    # ==================================================

    st.divider()

    st.header("🦠 Disease Associations")

    diseases = st.session_state.diseases

    if diseases:

        st.write(
            "Top disease associations identified for "
            f"**{gene['symbol']}**:"
        )

        for disease in diseases:

            col1, col2, col3 = st.columns(
                [4, 2, 2]
            )

            with col1:

                st.write(
                    f"**{disease['name']}**"
                )

            with col2:

                st.write(
                    disease["id"]
                )

            with col3:

                score = disease.get(
                    "score",
                    0
                )

                st.progress(
                    max(
                        0.0,
                        min(
                            float(score),
                            1.0
                        )
                    )
                )

                st.caption(
                    f"Association score: {score}"
                )

    else:

        st.info(
            "No disease associations were found "
            "for this gene."
        )


    # ==================================================
    # Biological Pathways
    # ==================================================

    st.divider()

    st.header("🧪 Biological Pathways")

    pathways = st.session_state.pathways

    if pathways:

        st.write(
            "Top Reactome pathways associated with "
            f"**{gene['symbol']}**:"
        )

        for pathway in pathways:

            col1, col2 = st.columns(
                [4, 2]
            )

            with col1:

                st.write(
                    f"**{pathway['name']}**"
                )

            with col2:

                st.caption(
                    f"Reactome ID: "
                    f"{pathway['id']}"
                )

    else:

        st.info(
            "No Reactome pathways were found "
            "for this gene."
        )


    # ==================================================
    # Therapeutic & Bioactivity Evidence
    # ==================================================

    st.divider()

    st.header(
        "💊 Therapeutic & Bioactivity Evidence"
    )

    chembl_target = (
        st.session_state.chembl_target
    )

    compounds = (
        st.session_state.compounds
    )

    if chembl_target:

        st.write(
            f"ChEMBL target: "
            f"**{chembl_target['name']}** "
            f"({chembl_target['chembl_id']})"
        )

        if compounds:

            st.write(
                "Experimental compounds with reported "
                "bioactivity against "
                f"**{gene['symbol']}**:"
            )

            for compound in compounds:

                with st.expander(
                    f"🧪 "
                    f"{compound['molecule_id']} — "
                    f"{compound['activity_type']}"
                ):

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write(
                            "**Activity Type:** "
                            f"{compound['activity_type']}"
                        )

                        st.write(
                            "**Activity Value:** "
                            f"{compound['value']} "
                            f"{compound['units']}"
                        )

                    with col2:

                        st.write(
                            "**ChEMBL Molecule ID:** "
                            f"{compound['molecule_id']}"
                        )

                    st.write(
                        "**Experimental Assay:**"
                    )

                    st.write(
                        compound["assay"]
                    )

            st.caption(
                "These records represent experimental "
                "bioactivity reported in ChEMBL and "
                "should not be interpreted as approved "
                "treatments or clinical recommendations."
            )

        else:

            st.info(
                "No experimental bioactivity records "
                "were found for this target in ChEMBL."
            )

    else:

        st.info(
            "No suitable ChEMBL target was found "
            "for this gene."
        )
    # ==================================================
    # Gene Research Network
    # ==================================================

    st.divider()

    st.header("🕸️ Gene Research Network")

    st.write(
        "Interactive visualization connecting the gene with its "
        "top disease associations, biological pathways, and "
        "experimental ChEMBL compounds."
    )

    network_html = create_gene_network(
        gene=gene,
        diseases=diseases,
        pathways=pathways,
        compounds=compounds
    )

    components.html(
        network_html,
        height=680,
        scrolling=False
    )

    st.caption(
        "Network nodes represent integrated evidence from "
        "Open Targets, Reactome, and ChEMBL."
    )

    # ==================================================
    # AI Research Interpretation
    # ==================================================

    st.divider()

    st.header(
        "🤖 AI Research Interpretation"
    )

    st.write(
        "Generate an AI-assisted interpretation "
        "of the integrated gene, disease, pathway, "
        "and bioactivity evidence."
    )

    if st.button(
        "Generate AI Insight",
        type="primary"
    ):

        with st.spinner(
            "AI is analyzing the integrated "
            f"evidence for {gene['symbol']}..."
        ):

            ai_insight, ai_error = (
                generate_ai_insight(
                    gene=gene,
                    diseases=diseases,
                    pathways=pathways,
                    compounds=compounds
                )
            )

        if ai_error:

            st.error(ai_error)

        else:

            st.session_state.ai_insight = (
                ai_insight
            )


    # --------------------------
    # Display AI Result
    # --------------------------

    if st.session_state.ai_insight:

        st.success(
            "AI research interpretation generated."
        )

        st.markdown(
            st.session_state.ai_insight
        )

        st.caption(
            "AI-generated research interpretation "
            "based on data retrieved from MyGene, "
            "Open Targets, Reactome, and ChEMBL. "
            "For research use only; not clinical advice."
        )