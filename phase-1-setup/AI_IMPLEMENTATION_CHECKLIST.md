# GovBid AI/ML Implementation Checklist

**Timeline**: Phase 1 (Weeks 1-12)  
**Owner**: Tech Lead + Backend Engineer  
**Goal**: Deploy economical multi-model AI pipeline by Week 8

---

## WEEK 1-2: FOUNDATION & API SETUP

### API Accounts & Credentials
- [ ] Create Mistral AI account (mistral.ai)
  - [ ] Get API key
  - [ ] Set up billing (cost limit: ₹2000/month for testing)
  - [ ] Test API with sample request
- [ ] Create OpenAI API account (openai.com)
  - [ ] Get API key for GPT-4o Mini
  - [ ] Set up billing (cost limit: ₹2000/month)
  - [ ] Test GPT-4o Mini API
- [ ] Verify Anthropic Claude API access
  - [ ] Confirm API key for Claude Haiku & Sonnet
  - [ ] Set up billing alerts
- [ ] Setup environment variables in `.env.local`:
  ```
  MISTRAL_API_KEY=sk_...
  OPENAI_API_KEY=sk_...
  ANTHROPIC_API_KEY=sk_...
  SENTENCE_TRANSFORMERS_HOME=/path/to/models
  ```

### Local Setup: Embeddings & Vector DB
- [ ] Install sentence-transformers library
  ```bash
  pip install sentence-transformers
  ```
- [ ] Download embedding model locally
  ```python
  from sentence_transformers import SentenceTransformer
  model = SentenceTransformer('all-MiniLM-L6-v2')  # 90MB download
  ```
- [ ] Install pgvector PostgreSQL extension
  ```sql
  CREATE EXTENSION IF NOT EXISTS vector;
  ```
- [ ] Create database tables for embeddings
  ```sql
  CREATE TABLE tender_embeddings (
    id BIGSERIAL PRIMARY KEY,
    tender_id VARCHAR UNIQUE,
    category VARCHAR,
    tender_text TEXT,
    embedding vector(384),
    created_at TIMESTAMP DEFAULT NOW()
  );
  
  CREATE INDEX idx_embedding ON tender_embeddings 
    USING ivfflat (embedding vector_cosine_ops);
  ```

### Python Dependencies
- [ ] Install AI/ML libraries:
  ```bash
  pip install mistralai openai anthropic
  pip install sentence-transformers
  pip install scikit-learn xgboost lightgbm pandas numpy
  pip install psycopg2-binary pgvector
  ```

**Deliverable**: All APIs working, local setup complete, environment configured

---

## WEEK 2-3: ML MODEL TRAINING

### Category Classification Model
- [ ] Data preparation
  - [ ] Collect 1,000+ historical tenders with UNSPSC category labels
  - [ ] Clean and preprocess tender texts
  - [ ] Validate category distribution (balance across 50+ categories)
- [ ] Feature engineering
  - [ ] Extract TF-IDF features (top 1000 features)
  - [ ] Include bigrams (word pairs) for better accuracy
- [ ] Model training
  - [ ] Train RandomForest classifier
    ```python
    from sklearn.pipeline import Pipeline
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.ensemble import RandomForestClassifier
    
    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
        ('classifier', RandomForestClassifier(n_estimators=100, max_depth=20))
    ])
    pipeline.fit(tender_texts, categories)
    ```
- [ ] Model evaluation
  - [ ] Accuracy: target >92%
  - [ ] F1-score per category: target >85%
  - [ ] Confusion matrix analysis
- [ ] Save model
  ```python
  import joblib
  joblib.dump(pipeline, 'models/category_classifier.pkl')
  ```
- [ ] Model versioning (commit to Git)

### Win Rate Prediction Model
- [ ] Data preparation
  - [ ] Collect 500+ historical bids with outcomes (won/lost)
  - [ ] Extract features:
    - Vendor turnover
    - License grade
    - Category experience
    - Bid price percentile
    - Submission speed
    - Bidder count
- [ ] Feature engineering
  - [ ] Normalize numerical features
  - [ ] Handle missing values
  - [ ] Create interaction features
- [ ] Model training
  - [ ] Train XGBoost classifier
    ```python
    import xgboost as xgb
    model = xgb.XGBClassifier(max_depth=6, learning_rate=0.1)
    model.fit(X_train, y_train)
    ```
- [ ] Model evaluation
  - [ ] ROC-AUC: target >0.80
  - [ ] Precision/Recall: target >0.75
  - [ ] Cross-validation (5-fold)
- [ ] Save model
  ```python
  joblib.dump(model, 'models/win_rate_predictor.pkl')
  ```

### Price Optimization Model
- [ ] Data preparation
  - [ ] Collect winning bids by category
  - [ ] Extract bid prices and associated features
- [ ] Feature engineering
  - [ ] Tender value, complexity, timeline
  - [ ] Vendor type, experience
  - [ ] Market competition level
- [ ] Model training
  - [ ] Train Quantile Regression (90th percentile)
    ```python
    from sklearn.ensemble import GradientBoostingRegressor
    model = GradientBoostingRegressor(loss='quantile', alpha=0.9)
    model.fit(X_train, y_train_price)
    ```
- [ ] Model evaluation
  - [ ] MAE (Mean Absolute Error): target <10% of median price
  - [ ] RMSE: target <15% of median price
- [ ] Save model
  ```python
  joblib.dump(model, 'models/price_optimizer.pkl')
  ```

**Deliverable**: 3 trained ML models saved in `models/` directory, accuracy logs documented

---

## WEEK 3-4: API INTEGRATION

### Mistral Integration (Tender Parsing)
- [ ] Create Mistral client wrapper
  ```python
  from mistralai.client import MistralClient
  
  class MistralAPI:
      def __init__(self, api_key):
          self.client = MistralClient(api_key=api_key)
      
      def parse_tender(self, tender_text):
          response = self.client.complete(
              model="mistral-7b-instruct",
              messages=[...],
              temperature=0.1  # Low temp for extraction
          )
          return response.choices[0].message.content
  ```
- [ ] Implement error handling
  - [ ] Retry logic (exponential backoff)
  - [ ] Fallback to rule-based parsing if API fails
  - [ ] Log all API calls and failures
- [ ] Implement cost tracking
  - [ ] Log tokens used per request
  - [ ] Weekly cost report
- [ ] Test with 100 sample tenders
  - [ ] Verify extraction accuracy >95%
  - [ ] Check JSON parsing reliability

### OpenAI GPT-4o Mini Integration (Simple Bids)
- [ ] Create OpenAI client wrapper
  ```python
  from openai import OpenAI
  
  class OpenAIAPI:
      def __init__(self, api_key):
          self.client = OpenAI(api_key=api_key)
      
      def generate_bid(self, prompt):
          response = self.client.chat.completions.create(
              model="gpt-4o-mini",
              messages=[{"role": "user", "content": prompt}],
              temperature=0.7,
              max_tokens=3000
          )
          return response.choices[0].message.content
  ```
- [ ] Implement streaming (for long responses)
- [ ] Cost tracking per bid
- [ ] Test with 50 sample bids
  - [ ] Quality rating by domain expert

### Claude Integration (Complex Bids)
- [ ] Use existing Anthropic SDK
  ```python
  import anthropic
  
  client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
  
  response = client.messages.create(
      model="claude-3-5-haiku-20241022",
      max_tokens=3000,
      messages=[...],
      temperature=0.7
  )
  ```
- [ ] Setup fallback logic (if Mistral fails → Claude Haiku)
- [ ] Cost monitoring
- [ ] Test with 20 complex bids

**Deliverable**: All 3 API clients working, error handling implemented, cost tracking active

---

## WEEK 5-6: RAG PIPELINE

### Vector Embedding Pipeline
- [ ] Store tender embeddings
  ```python
  from sentence_transformers import SentenceTransformer
  
  model = SentenceTransformer('all-MiniLM-L6-v2')
  
  def store_tender_embedding(tender_id, tender_text, category):
      embedding = model.encode(tender_text)
      db.execute("""
          INSERT INTO tender_embeddings (tender_id, category, embedding)
          VALUES (%s, %s, %s)
      """, (tender_id, category, embedding))
  ```
- [ ] Embed all historical tenders (1,000+)
- [ ] Create vector indices in PostgreSQL
  - [ ] Verify IVFFLAT index performance (<50ms per query)

### Similarity Search
- [ ] Implement `retrieve_similar_tenders()` function
  ```python
  def retrieve_similar_tenders(tender_text, category, top_k=5):
      query_embedding = model.encode(tender_text)
      results = db.execute("""
          SELECT tender_id, tender_text, 1 - (embedding <=> %s) AS sim
          FROM tender_embeddings
          WHERE category = %s
          ORDER BY sim DESC LIMIT %s
      """, (query_embedding, category, top_k))
      return results
  ```
- [ ] Test latency (<100ms for similarity search)
- [ ] Test result quality (top 5 should be relevant)

### RAG-Enhanced Bid Generation
- [ ] Integrate RAG into bid generation prompt
  ```python
  def generate_bid_with_rag(vendor, tender):
      similar_bids = retrieve_similar_tenders(
          tender['text'], 
          tender['category'],
          top_k=5
      )
      
      # Append examples to prompt
      prompt += "\nREFERENCE BIDS:\n"
      for bid in similar_bids:
          prompt += f"- {bid['bid_text']}\n"
      
      # Generate with examples
      return call_mistral(prompt)
  ```
- [ ] Verify quality improvement (with vs without RAG)
- [ ] Measure token savings (should reduce by 10-20%)

**Deliverable**: Vector DB with 1,000+ tender embeddings, RAG pipeline working, latency <100ms

---

## WEEK 6-7: HYBRID PIPELINE INTEGRATION

### End-to-End Tender Processing
- [ ] Wire up complete pipeline:
  ```
  Tender Input
    ↓
  [RULE CHECK] → Valid?
    ↓
  [ML CLASSIFIER] → Category + Confidence
    ↓
  [MISTRAL API] → Extract fields (Cheap)
    ↓
  [RAG SEARCH] → Similar bids
    ↓
  [MODEL SELECTION] → Complexity
    ↓
  [BID GENERATION] → Route to right model
    ↓
  [COMPLIANCE CHECK] → Rules + AI
    ↓
  [WIN PREDICTOR] → Show probability
    ↓
  BID READY
  ```
- [ ] Implement fallback chain
  - [ ] Try Mistral → Fail → Try Claude Haiku → Fail → Cached response
- [ ] Cost tracking per step
- [ ] Latency monitoring per step
- [ ] Add retry logic with exponential backoff

### Quality Gates
- [ ] Implement quality checks before returning to user:
  - [ ] Tender extraction: >95% confidence
  - [ ] Category classification: >85% confidence
  - [ ] Bid quality: Manual review flag if needed
  - [ ] Compliance score: Must pass rules
- [ ] Log all quality metrics to database

### Testing & Validation
- [ ] Test with 100 real tenders
- [ ] Compare with previous Claude-only approach:
  - [ ] Cost comparison
  - [ ] Quality comparison (bid satisfaction)
  - [ ] Latency comparison
  - [ ] Reliability (API failures, fallbacks)
- [ ] A/B test with users (10 vendors)

**Deliverable**: Full pipeline working end-to-end, quality gates active, testing complete

---

## WEEK 7-8: OPTIMIZATION & MONITORING

### Cost Optimization
- [ ] Analyze cost per tender by type
- [ ] Identify high-cost components
- [ ] Implement caching for repeated requests
  - [ ] Cache category classifications (1 day TTL)
  - [ ] Cache similar tender searches (7 days TTL)
  - [ ] Cache bid generation for duplicate tenders
- [ ] Batch API requests where possible
- [ ] Monitor for API rate limits

### Performance Optimization
- [ ] Profile each component for latency:
  - [ ] Tender parsing: target <2s
  - [ ] Category classification: target <0.1s
  - [ ] Bid generation: target <5s
  - [ ] Compliance check: target <3s
- [ ] Parallelize independent operations
  - [ ] Parsing + RAG search in parallel
  - [ ] Win prediction + price prediction in parallel
- [ ] Implement request timeouts (30s max)
- [ ] Use async/await for I/O operations

### Monitoring Dashboard
- [ ] Create cost tracking dashboard:
  ```python
  - Daily cost: ₹X
  - Weekly cost: ₹X
  - Monthly cost: ₹X (vs budget)
  - Cost per tender: ₹X
  - Cost by component (Mistral, OpenAI, etc.)
  ```
- [ ] Quality metrics dashboard:
  ```python
  - Tender extraction accuracy: 95%
  - Category classification accuracy: 94%
  - Bid quality score: 4.5/5
  - Compliance pass rate: 98%
  - Win prediction accuracy: 80%
  ```
- [ ] Performance dashboard:
  ```python
  - API response times
  - DB query times
  - End-to-end latency
  - Error rates by component
  ```
- [ ] Alert thresholds:
  - [ ] Daily cost > ₹5000 → Alert
  - [ ] API error rate > 5% → Alert
  - [ ] Latency > 10s → Alert

**Deliverable**: Optimized pipeline, monitoring dashboards, alert system active

---

## WEEK 8-9: FINE-TUNING & TRAINING

### ML Model Improvement
- [ ] Collect feedback data from Week 1-8
- [ ] Re-train category classifier with new data
  - [ ] Target improvement: 94% → 96% accuracy
- [ ] Re-train win predictor
  - [ ] More data = better accuracy
- [ ] Re-train price optimizer
  - [ ] Validate with actual winning prices

### API Model Selection Refinement
- [ ] A/B test model selection:
  - [ ] Mistral vs GPT-4o Mini for parsing
  - [ ] Claude Haiku vs GPT-4o Mini for medium bids
- [ ] Track quality & cost for each variant
- [ ] Optimize routing logic based on results

### Prompt Engineering
- [ ] Iterate on Mistral prompts for parsing
- [ ] Optimize RAG prompt structure
- [ ] Test different temperature settings
- [ ] Document best prompts

**Deliverable**: Improved ML models, optimized prompts, A/B test results

---

## WEEK 9-12: LAUNCH & PRODUCTION

### Production Readiness
- [ ] Code cleanup and documentation
- [ ] API key management (use secrets manager, not environment)
- [ ] Database backups for embeddings
- [ ] Disaster recovery plan (API outages, DB failure)
- [ ] Security review (no API keys in logs, etc.)

### Deployment
- [ ] Deploy to staging environment
- [ ] Full end-to-end testing
- [ ] Load testing (500 concurrent tenders)
- [ ] Stress testing (high token usage)
- [ ] Deploy to production (blue-green deployment)

### Customer Launch
- [ ] Soft launch with 5-10 beta customers
- [ ] Collect feedback on bid quality
- [ ] Monitor costs in production
- [ ] Gather quality metrics
- [ ] Make final adjustments based on feedback

### Documentation
- [ ] Document all AI/ML models
- [ ] Create runbook for monitoring/debugging
- [ ] Document cost breakdown and optimization tips
- [ ] Create vendor-facing FAQ on AI features

**Deliverable**: Production-ready AI pipeline, documented, monitored, launched

---

## COST TRACKING SPREADSHEET

| Week | Component | API Calls | Est. Cost | Actual Cost | Notes |
|------|-----------|-----------|-----------|-------------|-------|
| 1-2 | Setup & Testing | 100 | ₹200 | | API testing |
| 3-4 | ML Training | 0 | ₹0 | | Local training |
| 5-6 | API Integration | 500 | ₹500 | | Mistral + OpenAI |
| 7-8 | RAG + Testing | 1,000 | ₹1,200 | | Full pipeline test |
| 9-10 | Optimization | 500 | ₹600 | | Fine-tuning |
| 11-12 | Production | 5,000 | ₹6,000 | | ~500 tenders/day |
| **TOTAL PHASE 1** | | **7,600** | **₹8,500** | | **₹0.7L annual run-rate** |

---

## SIGN-OFF CHECKLIST

- [ ] Tech Lead: All components working, architecture sound
- [ ] Backend Engineer: API integration complete, error handling robust
- [ ] QA Engineer: All tests passing, quality metrics met
- [ ] CEO/Founder: Cost targets met (₹1-1.2L/year), quality approved

**Timeline**: Complete all items by Week 12 for Phase 1 MVP launch

---

**Version**: 1.0  
**Last Updated**: April 9, 2026  
**Status**: Ready for Implementation  
**Owner**: Tech Lead
