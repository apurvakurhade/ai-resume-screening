#  AI-Based Resume Screening System

An intelligent resume screening system that analyzes resumes against job descriptions using Natural Language Processing (NLP) techniques.
The system automatically ranks candidates based on similarity scores, helping reduce manual screening effort.


##  Features

* Automated resume matching
* TF-IDF based similarity scoring
* Candidate ranking
* REST API built with Flask
* Fast and lightweight


## Tech Stack

* Python
* Flask
* Scikit-learn
* NLP
* TF-IDF


## How It Works

1. Resumes and job descriptions are converted into TF-IDF vectors
2. Cosine similarity is calculated
3. Candidates are ranked based on matching scores



##  Run Locally

Install dependencies:

```
pip install -r requirements.txt
```

Start the server:

python app.py
```

Open:

http://127.0.0.1:5001/screen
```



##  Use Cases

* HR automation
* Candidate shortlisting
* Recruitment analytics


⭐ Built as part of an AI engineering project.
