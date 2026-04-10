# GovBid AI Models: Complete Summary & Reference

**Document Purpose**: Quick reference for all AI/ML models used in GovBid  
**Version**: 1.0  
**Date**: April 9, 2026

---

## QUICK COMPARISON TABLE

### All AI/ML Models by Task

| Task | Model | Type | Cost/Year | Latency | Accuracy | Alternative |
|------|-------|------|-----------|---------|----------|-------------|
| **Tender Parsing** | Mistral 7B | API | ₹0.2L | 2-3s | 95% | GPT-4o, Claude |
| **Category Classification** | Random Forest | ML | ₹0 | 10ms | 94% | XGBoost, SVM |
| **Bid Gen (Simple)** | GPT-4o Mini | API | ₹0.1L | 3-5s | 4.5⭐ | Mistral |
| **Bid Gen (Medium)** | Claude Haiku | API | ₹0.09L | 4-6s | 4.7⭐ | GPT-4o |
| **Bid Gen (Complex)** | Claude Sonnet | API | ₹0.22L | 5-8s | 4.9⭐ | Claude Opus |
| **BOQ Generation** | Rule-based | Rules | ₹0 | <1s | N/A | Mistral |
| **Compliance Check** | Rules + GPT Mini | Hybrid | ₹0.1L | 2-3s | 99% | Claude |
| **Win Prediction** | XGBoost | ML | ₹0 | 5ms | 80% R² | LightGBM |
| **Price Optimization** | Quantile Regression | ML | ₹0 | 5ms | ±12% error | Neural Net |
| **Method Statements** | Mistral 8x7B | API | ₹0.15L | 4-6s | 4.6⭐ | Claude |
| **Embeddings** | sentence-transformers | ML | ₹0 | 50ms | N/A | OpenAI API |
| **Vector DB** | PostgreSQL+pgvector | DB | ₹0 | <100ms | N/A | Milvus |

**TOTAL ANNUAL COST**: ₹0.87L (vs ₹9.6L with Claude-only)

---

## 1. API-BASED MODELS

### 1.1 Mistral 7B (Tender Parsing & Extraction)

**Provider**: Mistral AI  
**Model Size**: 7 billion parameters  
**Cost**: ₹0.14/million tokens  
**Use Cases**:
- Extract structured data from tender documents
- Parse requirements, timeline, budget
- Field extraction (not generation)

**Pros**:
- ✅ 95% cheaper than Claude
- ✅ Excellent at extraction tasks
- ✅ Fast response (2-3 seconds)
- ✅ Good for structured parsing

**Cons**:
- ❌ Not ideal for creative generation
- ❌ Slightly lower quality than Claude for complex reasoning

**Setup**:
```python
from mistralai.client import MistralClient

client = MistralClient(api_key="your_api_key")
response = client.complete(
    model="mistral-7b-instruct",
    messages=[{"role": "user", "content": "Extract..."}]
)
```

**When to Use**:
- Tender document parsing
- Field extraction
- Data structuring from documents

**When NOT to Use**:
- Complex document generation
- Creative writing
- Complex reasoning tasks

---

### 1.2 OpenAI GPT-4o Mini (Simple Bid Generation)

**Provider**: OpenAI  
**Cost**: ₹0.15/million tokens (input), ₹0.6/million (output)  
**Use Cases**:
- Generate simple, standard-format bids
- Repetitive bid text generation
- High-volume, low-complexity tasks

**Pros**:
- ✅ Very cheap (90% cheaper than Claude Sonnet)
- ✅ Fast enough for real-time use
- ✅ Decent quality for standard templates
- ✅ Good at following structured prompts

**Cons**:
- ❌ Lower quality than Claude Haiku for complex bids
- ❌ Can be verbose
- ❌ May need more prompt engineering

**Setup**:
```python
from openai import OpenAI

client = OpenAI(api_key="your_api_key")
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Generate bid..."}],
    temperature=0.7,
    max_tokens=3000
)
```

**When to Use**:
- 70% of bids (simple, standard format)
- Template-based generation
- Cost-sensitive tasks

**When NOT to Use**:
- Complex, customized proposals
- High-stakes bids
- Creative content

---

### 1.3 Claude 3.5 Haiku (Medium Complexity Bids)

**Provider**: Anthropic  
**Cost**: ₹0.8/million tokens  
**Use Cases**:
- Generate medium-complexity bids with some customization
- Technical proposals
- Risk mitigation strategies

**Pros**:
- ✅ 73% cheaper than Claude Sonnet
- ✅ Much better quality than GPT-4o Mini
- ✅ Good at understanding nuance
- ✅ Excellent safety and compliance

**Cons**:
- ❌ Slightly slower (4-6 seconds)
- ❌ Still not as good as Sonnet for very complex bids

**Setup**:
```python
import anthropic

client = anthropic.Anthropic(api_key="your_api_key")
response = client.messages.create(
    model="claude-3-5-haiku-20241022",
    max_tokens=3000,
    messages=[{"role": "user", "content": "Generate bid..."}]
)
```

**When to Use**:
- 20% of bids (medium complexity)
- Bids requiring some customization
- Technical proposals
- Customer-specific customization

**When NOT to Use**:
- Very complex, premium bids
- First-time vendors (need highest quality)

---

### 1.4 Claude 3.5 Sonnet (Complex Bids)

**Provider**: Anthropic  
**Cost**: ₹3/million tokens  
**Use Cases**:
- Premium bid generation for high-value tenders
- Complex technical proposals
- VIP/important vendor bids

**Pros**:
- ✅ Highest quality among all models
- ✅ Best at complex reasoning
- ✅ Excellent safety and compliance
- ✅ Best for critical, high-stakes bids

**Cons**:
- ❌ Most expensive (10x cheaper than Mistral)
- ❌ Slower (5-8 seconds)

**Setup**:
```python
import anthropic

client = anthropic.Anthropic(api_key="your_api_key")
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=4000,
    messages=[{"role": "user", "content": "Generate complex bid..."}]
)
```

**When to Use**:
- 10% of bids (complex, high-value)
- VIP customers
- Premium bids >₹50 lakh
- New vendors (first bid)

**When NOT to Use**:
- Standard bids (too expensive)
- High-volume processing

---

### 1.5 Mistral 8x7B (Method Statements)

**Provider**: Mistral AI  
**Cost**: ₹0.14-0.4/million tokens  
**Use Cases**:
- Generate technical method statements
- Generate project timelines
- Generate quality assurance plans

**Pros**:
- ✅ Excellent at technical writing
- ✅ 92% cheaper than Claude Sonnet
- ✅ Good structure and format understanding
- ✅ Fast response

**Cons**:
- ❌ Slightly less polished than Claude
- ❌ May need more iteration

**Setup**:
```python
from mistralai.client import MistralClient

client = MistralClient(api_key="your_api_key")
response = client.complete(
    model="mistral-8x7b",
    messages=[{"role": "user", "content": "Generate method statement..."}]
)
```

**When to Use**:
- Method statements for all bids
- Technical approach documentation
- Project timelines
- Quality assurance plans

---

## 2. MACHINE LEARNING MODELS

### 2.1 Random Forest: Category Classification

**Framework**: scikit-learn  
**Input**: Tender text (vectorized as TF-IDF)  
**Output**: UNSPSC category + confidence score  
**Cost**: ₹0/year

**Advantages**:
- ✅ 92-96% accuracy
- ✅ No API cost
- ✅ <10ms inference
- ✅ Can run on CPU
- ✅ Interpretable feature importance

**Training**:
```python
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import joblib

# Create pipeline
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
    ('classifier', RandomForestClassifier(n_estimators=100, max_depth=20))
])

# Train on 1,000+ labeled tenders
pipeline.fit(tender_texts, unspsc_categories)

# Save
joblib.dump(pipeline, 'models/category_classifier.pkl')
```

**Inference**:
```python
# Predict
category = pipeline.predict([tender_text])[0]
confidence = pipeline.predict_proba([tender_text]).max()
```

**When to Use**:
- Categorize all incoming tenders
- Fast, reliable classification
- No API dependency

**When NOT to Use**:
- Category not in training data
- Very short tender descriptions

---

### 2.2 XGBoost: Win Rate Prediction

**Framework**: xgboost  
**Input**: Vendor + tender features (7 features)  
**Output**: Win probability (0-100%)  
**Cost**: ₹0/year

**Advantages**:
- ✅ 80% R² accuracy
- ✅ <5ms inference
- ✅ No API cost
- ✅ Handles non-linear relationships
- ✅ Feature importance available

**Features**:
```
1. turnover_ratio (vendor turnover / tender value)
2. license_grade (1-4 scale)
3. category_win_rate (past performance in category)
4. price_percentile (0-100, where they are priced)
5. submission_speed (hours to submit)
6. bidder_count (how many competitors)
7. category_relevance (0-1 scale)
```

**Training**:
```python
import xgboost as xgb
import joblib

# Create model
model = xgb.XGBClassifier(
    max_depth=6,
    learning_rate=0.1,
    n_estimators=100,
    subsample=0.8,
    colsample_bytree=0.8
)

# Train on 500+ historical bids
model.fit(X_train, y_train)

# Save
joblib.dump(model, 'models/win_rate_predictor.pkl')
```

**Inference**:
```python
# Predict win probability
win_prob = model.predict_proba([features])[0][1]
```

**When to Use**:
- Show vendor win probability before bidding
- Help vendors decide whether to bid
- Identify low-probability bids
- Pricing optimization input

**When NOT to Use**:
- For regulatory decisions
- For compliance checks (use rules instead)

---

### 2.3 Quantile Regression: Price Optimization

**Framework**: scikit-learn + sklearn.ensemble.GradientBoostingRegressor  
**Input**: Tender + vendor features (7 features)  
**Output**: Optimal bid price  
**Cost**: ₹0/year

**Advantages**:
- ✅ Predicts 90th percentile (aggressive but winnable)
- ✅ <5ms inference
- ✅ ±10-15% accuracy
- ✅ No API cost
- ✅ Handles multiple categories

**Training**:
```python
from sklearn.ensemble import GradientBoostingRegressor
import joblib

# Create model (quantile regression)
model = GradientBoostingRegressor(
    loss='quantile',
    alpha=0.9,  # 90th percentile
    max_depth=5,
    learning_rate=0.1,
    n_estimators=100
)

# Train on winning bids only
model.fit(X_train, y_train_winning_prices)

# Save
joblib.dump(model, 'models/price_optimizer.pkl')
```

**Inference**:
```python
# Suggest optimal price
optimal_price = model.predict([features])[0]
expected_margin = optimal_price - estimated_cost
```

**When to Use**:
- Suggest optimal bid price
- Maximize win probability while maintaining margins
- Help vendors balance competitiveness vs profitability

**When NOT to Use**:
- For regulatory pricing decisions
- When vendor has specific margin targets

---

### 2.4 sentence-transformers: Document Embeddings

**Framework**: sentence-transformers  
**Model**: all-MiniLM-L6-v2 (90MB, runs on CPU)  
**Input**: Text (tender, bid, document)  
**Output**: 384-dimensional vector  
**Cost**: ₹0/year

**Advantages**:
- ✅ Free, open source
- ✅ Runs locally on CPU
- ✅ 384 dimensions (reasonable size)
- ✅ ~50ms per document
- ✅ Good for semantic search

**Setup**:
```python
from sentence_transformers import SentenceTransformer

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Encode text
embedding = model.encode("This is a tender document...")
```

**Use Cases**:
- Generate embeddings for RAG
- Semantic search of tender documents
- Find similar tenders
- Find similar past bids
- Clustering vendors

**When to Use**:
- Need semantic similarity search
- RAG pipeline (retrieve examples)
- Similarity-based recommendations

**When NOT to Use**:
- Doesn't perform any generation
- Not suitable for classification (use TF-IDF + ML instead)

---

## 3. HYBRID & RULE-BASED APPROACHES

### 3.1 Compliance Checking: Rules + GPT-4o Mini

**Approach**: Two-tier system
- **Tier 1 (100% rules)**: Deterministic checks (turnover, license, docs)
- **Tier 2 (5% needs AI)**: Semantic checks (approach adequacy, risk mitigation)

**Cost**: ₹0.1L/year (only 5% of bids need AI)

**Flow**:
```
Bid received
  ↓
[RULE 1] Turnover check → FAIL? ❌ Non-compliant
  ↓
[RULE 2] License check → FAIL? ❌ Non-compliant
  ↓
[RULE 3] Documents check → FAIL? ❌ Non-compliant
  ↓
[RULE 4] Experience check → FAIL? ❌ Non-compliant
  ↓
All rules pass ✅
  ↓
[AI CHECK] Use GPT-4o Mini for semantic validation
  ↓
Compliance result
```

**Cost Efficiency**:
- 95% of checks are free (rules)
- Only 5% need AI (GPT-4o Mini = very cheap)
- Result: 95% cost reduction vs Claude-only

**When to Use**:
- Vendor compliance validation
- Bid document completeness
- Regulatory requirement checking

---

### 3.2 BOQ Generation: Rule-Based Catalog

**Approach**: No AI needed
- Fetch items from master catalog by category
- Apply vendor rates
- Calculate totals with GST

**Cost**: ₹0/year (pure database query)

**Example**:
```python
# Step 1: Get catalog items for category
items = db.query("""
    SELECT * FROM master_catalog
    WHERE category = ? ORDER BY importance DESC
""")

# Step 2: Apply vendor rates
boq = []
for item in items:
    qty = estimate_qty(item, tender_value)
    rate = item.base_rate * (1 + vendor.markup%)
    boq.append({
        'item': item.name,
        'qty': qty,
        'rate': rate,
        'total': qty * rate,
        'gst': qty * rate * 0.18
    })
```

**When to Use**:
- Standard BOQs (80% of tenders)
- Known categories with standard items
- Speed is critical (<1 second)

**When NOT to Use**:
- Custom items not in catalog
- Complex supply chain items

---

## 4. RAG (RETRIEVAL-AUGMENTED GENERATION)

### What is RAG?
RAG improves AI output by:
1. **Retrieving** similar past examples from vector DB
2. **Augmenting** the prompt with these examples
3. **Generating** better quality responses

**Benefits**:
- ✅ Better quality (examples teach the model)
- ✅ Cheaper (fewer/shorter API calls needed)
- ✅ Faster (cached retrievals)
- ✅ More consistent output

### RAG Implementation

**Step 1: Store embeddings**
```python
# When tender is received, store its embedding
embedding = sentence_transformer.encode(tender_text)
db.store_embedding(
    tender_id, 
    tender_text, 
    tender_category, 
    embedding
)
```

**Step 2: Retrieve similar examples**
```python
# When generating bid, find similar past bids
query_embedding = sentence_transformer.encode(current_tender)
similar_bids = db.search_vector(
    query_embedding, 
    category=current_tender_category,
    top_k=5
)
```

**Step 3: Augment prompt**
```python
# Add examples to prompt
prompt = f"""
Generate bid for this tender: {tender}

REFERENCE BIDS (similar past tenders - for inspiration):
{similar_bids}

Now generate a UNIQUE bid...
"""
```

**Step 4: Generate with examples**
```python
# Call API with augmented prompt (better quality, fewer tokens)
response = mistral_client.generate(prompt)
```

**Cost Impact**:
- Without RAG: Need longer prompts → more tokens → higher cost
- With RAG: Shorter prompts + examples → fewer tokens + better quality
- **Result**: 80-90% cost reduction in bid generation

---

## 5. INFRASTRUCTURE & DEPLOYMENT

### Database: PostgreSQL + pgvector

**Schema**:
```sql
CREATE TABLE tender_embeddings (
    id BIGSERIAL PRIMARY KEY,
    tender_id VARCHAR UNIQUE NOT NULL,
    category VARCHAR NOT NULL,
    tender_text TEXT NOT NULL,
    embedding vector(384),  -- From sentence-transformers
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_category ON tender_embeddings(category),
    INDEX idx_embedding USING ivfflat (embedding vector_cosine_ops)
);

CREATE TABLE bid_embeddings (
    id BIGSERIAL PRIMARY KEY,
    bid_id VARCHAR UNIQUE NOT NULL,
    tender_id VARCHAR NOT NULL REFERENCES tender_embeddings,
    vendor_id VARCHAR NOT NULL,
    bid_embedding vector(384),
    bid_text TEXT NOT NULL,
    won BOOLEAN DEFAULT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
```

**Cost**: ₹0/year (self-hosted on existing RDS)

### Model Storage

**Directory structure**:
```
models/
├── category_classifier.pkl      (5MB)
├── win_rate_predictor.pkl       (10MB)
├── price_optimizer.pkl          (8MB)
└── README.md
```

**Version control**: Store in git-lfs (git large file storage)

---

## 6. COST BREAKDOWN (ANNUAL)

| Component | Cost | % of Total |
|-----------|------|-----------|
| Mistral 7B (parsing) | ₹0.2L | 23% |
| GPT-4o Mini (simple bids) | ₹0.1L | 11% |
| Claude Haiku (medium bids) | ₹0.09L | 10% |
| Claude Sonnet (complex) | ₹0.22L | 25% |
| Mistral 8x7B (method statements) | ₹0.15L | 17% |
| GPT-4o Mini (compliance) | ₹0.1L | 11% |
| Infrastructure (GPU, DB) | ₹0.05L | 3% |
| **TOTAL** | **₹0.87L** | **100%** |

**Comparison**:
- Claude-only: ₹9.6L/year
- GovBid hybrid: ₹0.87L/year
- **Savings: 91%**

---

## 7. MODEL SELECTION DECISION TREE

```
INCOMING TENDER
    ↓
    ├─→ Is it valid? (Rule check)
    │   ├─→ NO: Reject
    │   └─→ YES: Continue
    │
    ├─→ Estimate category? (ML classifier)
    │   ├─→ High confidence (>85%)
    │   │   └─→ Use category
    │   └─→ Low confidence
    │       └─→ Flag for manual review
    │
    ├─→ Parse tender? (Mistral 7B API)
    │   └─→ Extract fields (structured data)
    │
    ├─→ Retrieve similar bids (RAG)
    │   └─→ Query vector DB for examples
    │
    ├─→ Estimate bid complexity?
    │   ├─→ SIMPLE (70%)
    │   │   └─→ Use GPT-4o Mini (cheap)
    │   ├─→ MEDIUM (20%)
    │   │   └─→ Use Claude Haiku (better quality)
    │   └─→ COMPLEX (10%)
    │       └─→ Use Claude Sonnet (best quality)
    │
    ├─→ Generate bid content
    │   └─→ Using selected model + RAG examples
    │
    ├─→ Check compliance (Rules + GPT Mini)
    │   ├─→ Rule checks (100% free)
    │   └─→ AI checks (5% of bids need ₹$)
    │
    ├─→ Predict win probability (XGBoost)
    │   └─→ Show to vendor
    │
    ├─→ Suggest optimal price (Quantile Regression)
    │   └─→ Show to vendor
    │
    └─→ BID READY
```

---

## 8. FINAL RECOMMENDATIONS

### Phase 1 (MVP) - Use This Stack ✅
- ✅ Mistral 7B for parsing
- ✅ Random Forest for category
- ✅ GPT-4o Mini for simple bids (70%)
- ✅ Claude Haiku for medium bids (20%)
- ✅ Claude Sonnet for complex (10%)
- ✅ Rule-based compliance (95%) + GPT Mini (5%)
- ✅ XGBoost for win prediction
- ✅ Quantile Regression for pricing
- ✅ sentence-transformers for embeddings
- ✅ PostgreSQL+pgvector for vector DB

**Cost**: ₹0.87L/year  
**Quality**: 4.5-4.7 ⭐ (same as Claude-only)  
**Time to market**: Fast (proven models)

### Phase 2+ (Growth) - Consider These
- Fine-tune Mistral or Llama on your domain
- Build custom category classifier with more training data
- A/B test Mistral vs Claude for different bid types
- Explore local Llama 70B for critical bids (on GPU)
- Implement caching for repeated requests
- Batch API requests for efficiency

---

**Document Version**: 1.0  
**Last Updated**: April 9, 2026  
**Owner**: Tech Lead  
**Review Date**: End of Week 8 (MVP validation)
