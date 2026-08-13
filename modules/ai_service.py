import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


def generate_ai_insight(gene, diseases, pathways, compounds):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return None, "Gemini API key was not found."

    try:
        client = genai.Client(api_key=api_key)

        # Keep only the most relevant data for the prompt
        disease_data = diseases[:5]
        pathway_data = pathways[:5]
        compound_data = compounds[:5]

        prompt = f"""
You are a biomedical research assistant.

Analyze ONLY the biological evidence provided below.
Do not invent diseases, pathways, drugs, mechanisms, or clinical claims.

GENE
Symbol: {gene.get('symbol')}
Name: {gene.get('name')}
Function: {gene.get('summary')}

TOP DISEASE ASSOCIATIONS
{disease_data}

TOP BIOLOGICAL PATHWAYS
{pathway_data}

CHEMBL BIOACTIVITY EVIDENCE
{compound_data}

Create a concise research interpretation using these sections:

### Biological Role
Explain the major biological function of the gene.

### Disease Relevance
Interpret the strongest disease associations.

### Pathway Interpretation
Explain what the listed pathways suggest about the gene's biological role.

### Therapeutic & Bioactivity Perspective
Interpret the ChEMBL evidence carefully.
Do NOT describe experimental compounds as approved drugs unless the evidence says so.

### Integrated Research Insight
Connect the gene, diseases, pathways, and bioactivity evidence into one concise research conclusion.

Keep the explanation scientifically cautious and understandable to a bioinformatics researcher.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        if not response.text:
            return None, "Gemini returned an empty response."

        return response.text, None

    except Exception as error:
        return None, f"AI interpretation failed: {error}"