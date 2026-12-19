# MUC03 – PO Line Item Matching and Order Entry Automation

## Project Overview

This project focuses on automating purchase order (PO) line item matching for an industrial supplies distributor using Natural Language Processing (NLP), Machine Learning (ML), and Large Language Models (LLMs).

Customers often describe products using abbreviations, incomplete specifications, different measurement formats, and customer-specific part numbers. Manually matching these descriptions with catalogue products is time-consuming and can result in incorrect shipments.

The objective is to develop an intelligent matching system that identifies the most suitable catalogue SKU, reduces manual workload, and maintains a wrong-match rate below 2% for automatically processed orders.

---

## Business Problem

An industrial supplies distributor operates across eight branches in India and manages approximately 15,000 catalogue products.

The current manual order entry process faces several challenges.

- Inconsistent customer descriptions
- Product abbreviations and spelling mistakes
- Missing product specifications
- Similar products with different sizes and grades
- Customer-specific part numbers
- High manual processing time
- Incorrect product shipments

### Existing Business Situation

| Business Metric | Current Value |
|---|---:|
| Monthly order lines | 41,700 |
| Average manual entry time | 2 minutes |
| Monthly manual workload | 1,400 hours |
| Wrong shipment rate | 2.2% |
| Pending order lines | 25,000 |

---

## Project Objectives

- Understand the challenges involved in matching purchase order descriptions.
- Perform data cleaning and text preprocessing.
- Analyse historical order patterns and wrong shipments.
- Develop a TF-IDF similarity baseline.
- Implement sentence embeddings for semantic similarity.
- Compare local and hosted LLMs for attribute extraction.
- Develop an improved matching system using CatBoost.
- Establish a confidence-based automation threshold.
- Maintain an automatic wrong-match rate below 2%.
- Generate predictions for all 25,000 pending order lines.
- Estimate monthly business hours saved through automation.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Project implementation |
| Jupyter Notebook | Development and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Scikit-learn | TF-IDF and feature extraction |
| SciPy | Sparse matrix operations |
| Sentence Transformers | Text embeddings |
| CatBoost | Candidate classification and ranking |
| Ollama | Local LLM execution |
| Gemini API | Hosted LLM execution |
| Python-dotenv | API key management |
| HTML, CSS and JavaScript | Interactive dashboard |

---

## Project Structure

```text
Vignesh_MUC03/
│
├── Vignesh_MUC03.ipynb
├── EDA_VIGNESH.IPYNB
├── index.html
├── README.md
│
├── MUC03_Catalogue.csv
├── MUC03_Order_Lines.csv
├── MUC03_Attribute_Gold_Set.csv
├── MUC03_Customer_Cross_Reference.csv
├── MUC03_Path3_PO_Line_Matching 1.docx
│
├── Results1/
│   ├── cleaned_catalogue.csv
│   ├── cleaned_orders.csv
│   ├── Vignesh_MUC03_Pending_Predictions.csv
│   ├── Gold_Attributes.csv
│   ├── Gold_Timing.csv
│   ├── llama3.2_3b.jsonl
│   ├── gemini-3.1-flash-lite.jsonl
│   ├── minilm_05367586b7fa.npy
│   ├── gold_summary.log
│   └── hosted_progress.log
│
├── finish_gold.py
├── refresh_gold.py
├── resume_gold.py
├── refresh_dashboard.py
├── .env
└── .gitignore
```

---

## Dataset Description

The project uses four synthetic datasets representing real-world industrial supply operations.

| Dataset | Records | Description |
|---|---:|---|
| MUC03_Catalogue.csv | 15,351 | Product catalogue and specifications |
| MUC03_Order_Lines.csv | 250,000 | Historical and pending purchase orders |
| MUC03_Customer_Cross_Reference.csv | 4,252 | Customer-specific part number mappings |
| MUC03_Attribute_Gold_Set.csv | 1,000 | Manually verified product attributes |

### Order Distribution

| Order Status | Records |
|---|---:|
| Matched Orders | 225,000 |
| Pending Orders | 25,000 |
| Total Orders | 250,000 |

---

## Project Workflow

```mermaid
flowchart TD

A[Raw Datasets] --> B[Exploratory Data Analysis]
B --> C[Data Cleaning and Preprocessing]

C --> D[TF-IDF Similarity]
C --> E[Sentence Embeddings]
C --> F[LLM Attribute Extraction]
C --> G[Historical Order Analysis]

D --> H[Baseline Evaluation]
E --> H

F --> I[Llama and Gemini Comparison]

G --> J[Candidate Generation]
J --> K[Top 5 Candidate SKUs]
K --> L[Feature Engineering]
L --> M[CatBoost Classifier]
M --> N[Confidence Score]

N --> O{Confidence Threshold}

O -->|At least 0.862| P[Automatic Matching]
O -->|Below 0.862| Q[Human Review]

P --> R[Final Predictions]
Q --> R

R --> S[Business Impact Analysis]
```

Verified customer part numbers and unique catalogue descriptions are handled through direct lookup rules. Unresolved customer-specific codes are always routed for human review.

---

##  Exploratory Data Analysis

Exploratory Data Analysis was performed to understand the dataset and identify factors associated with matching difficulties.

The analysis includes:

- Dataset dimensions and data types
- Missing value analysis
- Duplicate record identification
- Product category distribution
- Customer order patterns
- Historical wrong shipment analysis
- Manual entry time analysis
- Product description inconsistencies
- Missing product attributes

### Key Findings

- Customer-specific part numbers require separate reference mappings.
- Similar product descriptions can correspond to different SKUs.
- Missing measurements make product identification difficult.
- Abbreviations and inconsistent formatting reduce direct matching accuracy.
- Customers frequently omit product length, finish and material.

---

## Data Cleaning and Preprocessing

Text preprocessing was performed to standardize customer descriptions and catalogue descriptions.

### Cleaning Operations

- Lowercase conversion
- Removal of unnecessary special characters
- Removal of unwanted spaces
- Abbreviation expansion
- Measurement standardization
- Removal of irrelevant order instructions
- Duplicate reference handling
- Preservation of fractions and thread measurements
- Customer part number extraction

### Example

**Raw Description**

```text
HHCS 1/2-13 X 2 GR 5 ZP
```

**Processed Description**

```text
hex cap screw 1/2-13 x 2 grade 5 zinc plated
```

### Common Abbreviations

| Abbreviation | Expanded Form |
|---|---|
| HHCS | Hex Cap Screw |
| SHCS | Socket Head Cap Screw |
| STL | Steel |
| ALY | Alloy |
| ZP | Zinc Plated |
| BO | Black Oxide |
| PLN | Plain |
| GR | Grade |
| PK | Pack |

---

##  Time-Based Data Splitting

A time-based data split was used to prevent future information from entering the training process.

| Dataset Period | Purpose |
|---|---|
| June – August 2026 | Historical matching and feature generation |
| September 2026 | CatBoost training |
| October 2026 | Validation and threshold selection |
| November 1–11, 2026 | Final testing |
| November 12–30, 2026 | Pending order predictions |

### Dataset Split

| Dataset | Records |
|---|---:|
| Historical and training data | 166,539 |
| Validation data | 42,791 |
| Testing data | 14,974 |
| Pending data | 25,000 |

Matched records from November 12 were excluded from model development because matched and pending orders overlap on that date.

---

##  TF-IDF Baseline

TF-IDF stands for Term Frequency–Inverse Document Frequency.

It converts textual descriptions into numerical vectors based on the importance of individual words and product codes.

Cosine similarity is used to identify catalogue descriptions that are most similar to customer order descriptions.

### Advantages

- Simple implementation
- Effective for exact product codes
- Low computational cost
- Easy to interpret

### Limitations

- Limited understanding of semantic meaning
- Sensitive to spelling differences
- Difficulty handling missing specifications

---

##  Sentence Embeddings

Sentence embeddings convert product descriptions into numerical vectors that represent their contextual meaning.

### Model Used

```text
sentence-transformers/all-MiniLM-L6-v2
```

The model generates embeddings for catalogue descriptions and customer order descriptions.

Normalized vector similarity is used to retrieve the most relevant catalogue products.

Generated embeddings are saved as a NumPy file to avoid repeated calculations.

---

## Baseline Model Comparison

Both methods were evaluated using the same 2,000 records sampled from the November test period.

| Model | Top-1 Accuracy | Top-5 Accuracy |
|---|---:|---:|
| TF-IDF | 27.15% | 51.90% |
| MiniLM Embeddings | 24.15% | 43.30% |

### Evaluation Metrics

**Top-1 Accuracy**

The percentage of orders where the first suggested SKU matches the correct SKU.

**Top-5 Accuracy**

The percentage of orders where the correct SKU appears among the first five suggestions.

### Observation

TF-IDF performed better than sentence embeddings on this dataset.

One possible explanation is that industrial product matching depends heavily on exact numerical measurements, thread specifications, grades and product codes.

Even a small numerical difference can represent a completely different product.

---

## LLM Attribute Extraction

Attribute extraction converts unstructured customer descriptions into structured product specifications.

Two language models were evaluated.

| Model | Type |
|---|---|
| Llama 3.2:3B | Local LLM |
| Gemini 3.1 Flash-Lite | Hosted LLM |

### Extracted Attributes

- Product Type
- Material
- Size
- Length
- Grade
- Finish

### Hallucination

Hallucination occurs when a language model generates an attribute that the customer never mentioned.

For example, if the customer does not specify the product material but the model predicts Steel, the prediction is considered an invented attribute.

The prompt instructs both models to return `NOT STATED` whenever information is missing.

### LLM Evaluation Results

| Metric | Llama 3.2:3B | Gemini 3.1 Flash-Lite |
|---|---:|---:|
| Mean Attribute Accuracy | 35.96% | 62.90% |
| Hallucination Rate | 16.61% | 7.07% |
| Mean Processing Time | 48.19 sec | 40.77 sec |
| Median Processing Time | 9.32 sec | 2.76 sec |
| Completed Records | 1,000 | 979 |
| Assumed API Cost per 1,000 Lines | ₹0 | ₹0 |

The comparison uses 979 shared gold records. Gemini processing stopped after reaching its daily API quota.

Mean processing times include recorded interruptions and retries. Median processing time provides a better representation of typical response speed.

The cost estimate assumes Gemini free-tier usage and excludes local hardware and electricity costs.


---

## Feature Engineering

Fourteen features were created to help the model distinguish correct and incorrect SKU candidates.

| Feature | Description |
|---|---|
| score | Candidate text-matching score |
| gap | Difference from the highest candidate score |
| lead | Difference between the first and second candidate scores |
| spread | Difference between the first and sixth candidate scores |
| bought | Previous purchases of the SKU by the customer |
| frequency | Historical SKU frequency including the catalogue example |
| type | Encoded product type |
| words | Number of words in the processed description |
| digits | Number of numerical digits |
| exact | Unique cleaned catalogue description match |
| same | Previous SKU associated with the same wording |
| count | Number of previous occurrences of the description |
| different | Number of distinct historical SKUs for the description |
| catalogue | Standardized catalogue description match |

---


##  Improved Model Performance

### Comparison on 2,000 Test Records

| Model | Top-1 Accuracy |
|---|---:|
| TF-IDF | 27.15% |
| MiniLM Embeddings | 24.15% |
| CatBoost-Based Matching System | 74.70% |

### Accuracy Improvement

| Comparison | Improvement |
|---|---:|
| Improved Matcher vs TF-IDF | 47.55 percentage points |
| Improved Matcher vs MiniLM | 50.55 percentage points |

The improved matching system achieved an overall Top-1 accuracy of 75.31% on the complete November test dataset containing 14,974 records.

---


## Final Evaluation Results

The final model was evaluated on historical orders from November 1–11, 2026.

| Performance Metric | Result |
|---|---:|
| Total Test Records | 14,974 |
| Overall Top-1 Accuracy | 75.31% |
| Automatically Matched Orders | 8,148 |
| Correct Automatic Matches | 8,031 |
| Incorrect Automatic Matches | 117 |
| Human Review Orders | 6,826 |
| Automation Coverage | 54.41% |
| Automatic Matching Accuracy | 98.56% |
| Wrong-Match Rate | 1.44% |
| Maximum Allowed Wrong-Match Rate | 2.00% |

The model satisfied the business requirement of keeping automatically processed wrong matches below 2% on the historical test dataset.

---

##  Business Impact

### Monthly Time Savings

| Metric | Value |
|---|---:|
| Monthly Order Lines | 41,700 |
| Automation Coverage | 54.41% |
| Estimated Automatic Order Lines | 22,691 |
| Average Entry Time per Eligible Line | 112.35 seconds |
| Monthly Hours Saved | 708.17 hours |
| Approximate Annual Hours Saved | 8,498 hours |
| Equivalent Monthly Working Days Saved | 88.52 days |



---

## 15. Pending Order Predictions

The final matching system was applied to all 25,000 pending orders.

| Route | Number of Orders | Percentage |
|---|---:|---:|
| Automatic Matching | 13,764 | 55.06% |
| Human Review | 11,236 | 44.94% |
| Total | 25,000 | 100% |


---

##  Installation and Setup

### Step 1 – Install Required Libraries

```bash
pip install pandas numpy scipy matplotlib scikit-learn catboost sentence-transformers requests python-dotenv jupyter
```

### Step 2 – Install Ollama

Download and install Ollama from the official website.

https://ollama.com/

Download the local language model.

```bash
ollama pull llama3.2:3b
```

Run the model.

```bash
ollama run llama3.2:3b
```

### Step 3 – Configure Gemini API Key

Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_api_key_here
```

Generate an API key using Google AI Studio.

https://aistudio.google.com/

Keep the `.env` file private and exclude it from version control.

### Step 4 – Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the main notebook.

```text
Vignesh_MUC03.ipynb
```

Execute the cells sequentially from beginning to end.

### Step 5 – Run LLM Evaluation

To reuse existing saved model responses, keep the following setting.

```python
run_full = False
```

To process remaining gold records, set:

```python
run_full = True
```

Ensure Ollama is running and the Gemini API key is configured before starting live evaluation.

---



---

## Limitations

- Similar products may differ by a single measurement or specification.
- Missing customer information can prevent reliable matching.
- Historical purchasing behaviour may change over time.
- LLMs may generate incorrect or unstated attributes.
- Exact text evaluation can penalize equivalent units and alternative spellings.
- Gemini free-tier rate limits can interrupt evaluation.
- Pending order accuracy requires independent verification.
- Estimated time savings depend on future order volume and product distribution.

---



## Conclusion

The project demonstrates how Natural Language Processing and Machine Learning can improve industrial purchase order matching.

The improved matching system achieved:

- **75.31% overall matching accuracy**
- **98.56% automatic matching accuracy**
- **54.41% automation coverage**
- **1.44% wrong-match rate**
- **708 estimated monthly hours saved**
- **25,000 pending orders processed**

The solution demonstrates the potential to reduce manual workload while maintaining the required matching quality.

The LLM evaluation also highlights the importance of validating extracted information before using it in business-critical decisions.

---

## Author

**Vignesh Babu**
**gvignesh.in**
