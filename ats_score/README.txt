Now I want to take the next step : Phase 2 – Resume Parsing (NER with Transformers)

Goal: Extract structured data (skills, education, experience, contact info).

🔹 Tasks

Define entities you want to extract:

NAME, EMAIL, PHONE, EDUCATION, SKILL, COMPANY, ROLE, DATE.

Use Hugging Face pre-trained NER models (like dslim/bert-base-NER).

Fine-tune model on resume-specific labeled data.

🔹 Libraries

transformers, datasets (Hugging Face)

spaCy (with transformer pipeline for easier NER)

🔹 Datasets

Custom annotation using Doccano
 (label resumes with entity tags).

Public NER datasets → then adapt to resumes.

✅ Milestone 2: Achieve a fine-tuned transformer model that extracts structured data from resumes.




steps:

1.Turn Doccano JSONL into a HF datasets dataset.

2.Prepare labels and token-level alignment (the critical bit).

3.Fine-tune a transformer NER model (dslim/bert-base-NER) with Trainer.

4.Evaluate + save the model.

5.Integrate the fine-tuned model into your app for inference.