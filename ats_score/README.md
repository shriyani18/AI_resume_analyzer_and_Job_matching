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

&nbsp;(label resumes with entity tags).



Public NER datasets → then adapt to resumes.



✅ Milestone 2: Achieve a fine-tuned transformer model that extracts structured data from resumes.









##### **steps:**



1.Turn Doccano JSONL into a HF datasets dataset.



2.Prepare labels and token-level alignment (the critical bit).



3.Fine-tune a transformer NER model (dslim/bert-base-NER) with Trainer.



4.Evaluate + save the model.



5.Integrate the fine-tuned model into your app for inference.







##### **Quick overview (files you’ll add):** 



**doccano\_to\_hf.py** — convert Doccano JSONL → HF dataset (character spans → token labels).



**prepare\_labels\_and\_tokenize.py** — tokenize \& align labels using the chosen tokenizer.



**train\_ner.py** — training script using transformers.Trainer.



**ner\_resume.py** — inference helper that loads your saved model and exposes extract\_entities\_from\_text().



Optional: **spacy\_pipeline.md** — short notes if you want spaCy integration.









##### **Prerequisites / Installation :**





python -m venv venv

venv\\Scripts\\activate    # Windows

\# or

source venv/bin/activate # mac/linux



pip install --upgrade pip

pip install transformers datasets seqeval tokenizers torch torchvision torchaudio





\# If you want spaCy:

pip install spacy spacy-transformers









### **STEPS ::**



**Step 1 — Export labeled data from Doccano**

Save file: labeled\_resumes.jsonl.





**Step 2 — Convert Doccano JSONL → Hugging Face format**

Create doccano\_to\_hf.py:



**Step 3 — Tokenize \& align labels (the hard part)**

prepare\_labels\_and\_tokenize.py



**Step 4 — Train with Trainer**

Create train\_ner.py:



**Step 5 — Inference: use pipeline in your app**

Create ner\_resume.py (to integrate into resume\_extractor.py):



Integration in resume\_extractor.py



Instead of regex-only basic extraction, call









##### **Final notes \& next steps ::**



Label quality is the most important factor. Label several hundred resumes in Doccano for good results (start with 200–500 sentences labeled).



Save your final model (resume\_ner\_model) and include it in your Streamlit deployment.



After integration, you can combine rule-based extraction (regex for email/phone) with NER outputs to increase robustness.



When you’re ready, I can:



produce a single ready-to-run script that does the whole flow (convert → tokenize → train), or



give you a small notebook that walks through one sample step by step.





**Step 1: Export labeled data from Doccano ::**

---

**1.Install / run Doccano**

**2.Create a Sequence Labeling project**

**3.Prepare the texts to upload**

**4.Annotation guidelines — how to label correctly (important!)**

**5.Annotate**

**6.Export as JSONL**

**7.Validate your export (very important)**

**8.Common gotchas \& fixes**

**9.How many labels / how much data?**

**10.After export — next steps (brief)**





* #### **Checklist before you hand the JSONL to training**



 **Each JSON line has a "text" string.**



 **Each label is \[start, end, label] with 0 <= start < end <= len(text).**



 **Substring text\[start:end] indeed matches the entity you intended.**



 **Labels are consistent and use the exact set you plan to train on.**



 **Save as UTF-8 and name it labeled\_resumes.jsonl**



1.python doccano_to_hf.py labeled_resumes.jsonl
Step 2 — Convert Doccano JSONL → Hugging Face format

Create doccano_to_hf.py:
