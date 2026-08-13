# 🧬 Gene2Insight AI

## AI-Powered Gene–Disease–Drug Research Intelligence

Gene2Insight AI is an AI-assisted biomedical research prototype designed to integrate gene information, disease associations, biological pathways, and experimental compound bioactivity evidence into a single platform.

The platform combines structured information from multiple biomedical databases with Generative AI to provide researchers with an integrated and easy-to-understand view of a gene and its biological relevance.

---

## 🎯 Problem Statement

Biomedical information related to a gene is often distributed across multiple databases.

Researchers may need to independently explore different resources to understand:

- Gene characteristics and biological functions
- Gene–disease associations
- Biological pathways
- Experimental compound bioactivity
- Overall biological and therapeutic relevance

This makes preliminary gene investigation fragmented and time-consuming.

Gene2Insight AI aims to simplify this process by integrating information from multiple biomedical resources into a single research interface.

---

## 💡 Proposed Solution

The user enters a human gene symbol such as:

BRCA1, TP53, or EGFR

Gene2Insight AI automatically retrieves and integrates relevant biological information and presents it through:

- Gene overview and biological function
- Disease associations and association scores
- Biological pathways
- Experimental compound bioactivity evidence
- Interactive gene research network
- AI-assisted research interpretation

---

## ✨ Key Features

### 🧬 Gene Information

Retrieves gene-level information including:

- Gene symbol
- NCBI Gene ID
- Chromosome
- Official gene name
- Cytogenetic location
- Biological function
- Gene aliases

Data source: MyGene

### 🦠 Disease Associations

Retrieves disease associations for the selected gene and displays the strongest associations along with their evidence scores.

Data source: Open Targets

### 🧪 Biological Pathways

Retrieves biological pathways associated with the selected gene.

Data source: Reactome

### 💊 Therapeutic & Bioactivity Evidence

Retrieves experimental compound bioactivity records associated with the corresponding biological target.

Information may include:

- ChEMBL molecule ID
- Activity type
- Activity value
- Activity units
- Experimental assay information

Data source: ChEMBL

These records represent experimental bioactivity evidence and should not be interpreted as approved treatments or clinical recommendations.

### 🕸️ Interactive Research Network

Provides an interactive network connecting the selected gene with:

- Diseases
- Biological pathways
- Experimental compounds

The visualization helps users explore relationships between different types of biological evidence.

### 🤖 AI Research Interpretation

Gene2Insight AI uses Gemini to generate a structured interpretation of the retrieved biological evidence.

The AI generates sections covering:

- Biological role
- Disease relevance
- Pathway interpretation
- Therapeutic and bioactivity perspective
- Integrated research insight

The biological evidence is retrieved from biomedical databases first and then supplied to the language model for interpretation.

---

## 🏗️ Architecture

User Gene Symbol
        |
        v
Gene2Insight AI
        |
        +---- MyGene -------- Gene Information
        |
        +---- Open Targets -- Disease Associations
        |
        +---- Reactome ------ Biological Pathways
        |
        +---- ChEMBL -------- Bioactivity Evidence
        |
        v
Integrated Biological Evidence
        |
        +---- Interactive Network Visualization
        |
        v
Gemini AI
        |
        v
AI Research Interpretation

---

## 🛠️ Technology Stack

- Python 3.11
- Streamlit
- Requests
- MyGene
- Open Targets
- Reactome
- ChEMBL
- Google Gemini API
- Google GenAI Python SDK
- PyVis
- NetworkX
- python-dotenv

---

## 📁 Project Structure

Gene2Insight-AI/

    app.py
    requirements.txt
    README.md
    .gitignore

    modules/
        __init__.py
        gene_service.py
        disease_service.py
        pathway_service.py
        drug_service.py
        ai_service.py
        visualization_service.py

---

## ⚙️ Installation

### 1. Create a virtual environment

```bash
python -m venv .venv
# 🧬 Gene2Insight AI

## AI-Powered Gene–Disease–Drug Research Intelligence

Gene2Insight AI is an AI-assisted biomedical research prototype designed to integrate gene information, disease associations, biological pathways, and experimental compound bioactivity evidence into a single platform.

The platform combines structured information from multiple biomedical databases with Generative AI to provide researchers with an integrated and easy-to-understand view of a gene and its biological relevance.

---

## 🎯 Problem Statement

Biomedical information related to a gene is often distributed across multiple databases.

Researchers may need to independently explore different resources to understand:

- Gene characteristics and biological functions
- Gene–disease associations
- Biological pathways
- Experimental compound bioactivity
- Overall biological and therapeutic relevance

This makes preliminary gene investigation fragmented and time-consuming.

Gene2Insight AI aims to simplify this process by integrating information from multiple biomedical resources into a single research interface.

---

## 💡 Proposed Solution

The user enters a human gene symbol such as:

BRCA1, TP53, or EGFR

Gene2Insight AI automatically retrieves and integrates relevant biological information and presents it through:

- Gene overview and biological function
- Disease associations and association scores
- Biological pathways
- Experimental compound bioactivity evidence
- Interactive gene research network
- AI-assisted research interpretation

---

## ✨ Key Features

### 🧬 Gene Information

Retrieves gene-level information including:

- Gene symbol
- NCBI Gene ID
- Chromosome
- Official gene name
- Cytogenetic location
- Biological function
- Gene aliases

Data source: MyGene

### 🦠 Disease Associations

Retrieves disease associations for the selected gene and displays the strongest associations along with their evidence scores.

Data source: Open Targets

### 🧪 Biological Pathways

Retrieves biological pathways associated with the selected gene.

Data source: Reactome

### 💊 Therapeutic & Bioactivity Evidence

Retrieves experimental compound bioactivity records associated with the corresponding biological target.

Information may include:

- ChEMBL molecule ID
- Activity type
- Activity value
- Activity units
- Experimental assay information

Data source: ChEMBL

These records represent experimental bioactivity evidence and should not be interpreted as approved treatments or clinical recommendations.

### 🕸️ Interactive Research Network

Provides an interactive network connecting the selected gene with:

- Diseases
- Biological pathways
- Experimental compounds

The visualization helps users explore relationships between different types of biological evidence.

### 🤖 AI Research Interpretation

Gene2Insight AI uses Gemini to generate a structured interpretation of the retrieved biological evidence.

The AI generates sections covering:

- Biological role
- Disease relevance
- Pathway interpretation
- Therapeutic and bioactivity perspective
- Integrated research insight

The biological evidence is retrieved from biomedical databases first and then supplied to the language model for interpretation.

---

## 🏗️ Architecture

User Gene Symbol
        |
        v
Gene2Insight AI
        |
        +---- MyGene -------- Gene Information
        |
        +---- Open Targets -- Disease Associations
        |
        +---- Reactome ------ Biological Pathways
        |
        +---- ChEMBL -------- Bioactivity Evidence
        |
        v
Integrated Biological Evidence
        |
        +---- Interactive Network Visualization
        |
        v
Gemini AI
        |
        v
AI Research Interpretation

---

## 🛠️ Technology Stack

- Python 3.11
- Streamlit
- Requests
- MyGene
- Open Targets
- Reactome
- ChEMBL
- Google Gemini API
- Google GenAI Python SDK
- PyVis
- NetworkX
- python-dotenv

---

## 📁 Project Structure

Gene2Insight-AI/

    app.py
    requirements.txt
    README.md
    .gitignore

    modules/
        __init__.py
        gene_service.py
        disease_service.py
        pathway_service.py
        drug_service.py
        ai_service.py
        visualization_service.py

---

## ⚙️ Installation

### 1. Create a virtual environment

```bash
python -m venv .venv
2. Activate the virtual environment

Windows PowerShell:

.\.venv\Scripts\Activate.ps1
3. Install dependencies
pip install -r requirements.txt
🔑 Gemini API Configuration

The Gemini API key is intentionally not included in this repository/project folder for security reasons.

Create a .env file in the project root:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

The .env file is excluded from version control through .gitignore.

▶️ Run the Application

After installing the dependencies and configuring the Gemini API key:

streamlit run app.py

Open the local Streamlit address displayed in the terminal.

Enter a human gene symbol such as:

BRCA1
TP53
EGFR

and click Analyze Gene.

🤖 AI-Assisted Development

AI-assisted development techniques were used throughout rapid prototyping.

AI was leveraged for:

Brainstorming the initial solution architecture
Generating and refining initial code implementations
Understanding and integrating biomedical APIs
Debugging API and Python errors
Improving the application workflow and interface
Rapidly iterating on the prototype

Individual services and API responses were tested independently before being integrated into the final application.

🚧 Challenges

Some of the major challenges encountered during development included:

Integrating heterogeneous biomedical APIs
Handling different biological identifiers across databases
Adapting to API schema differences
Mapping genes to appropriate ChEMBL targets
Managing Streamlit application state
Integrating AI-generated interpretation while keeping the underlying biological evidence grounded in external databases
📚 Key Learnings

The project provided practical experience with:

Biomedical API integration
Python-based application development
Modular software architecture
REST and biological data APIs
Generative AI integration
Prompt design
Environment-variable and API-key management
Interactive biological network visualization
AI-assisted rapid prototyping
🔮 Future Improvements

Potential future extensions include:

Scientific literature integration
PubMed-based supporting evidence
Gene variant analysis
Additional drug and clinical trial databases
Improved evidence ranking
AI-based literature summarization
Exportable research reports
Comparison of multiple genes
More advanced knowledge-graph visualization