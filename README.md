# Predicting Programming Success using Machine Learning

An end-to-end, research-driven Machine Learning and Django-based web application designed to predict programming success, placement readiness, and ranking outcomes by integrating programming task metrics, and questionnaire-based assessments.

---

## Abstract

Traditional methods for evaluating programming ability rely heavily on written examinations and manual assessments, which often fail to capture real-world programming behavior and psychological factors. This project presents an automated assessment framework that leverages machine learning techniques to predict programming success using a multi-dimensional dataset comprising psychological scales, programming task performance, and student-answered questionnaires.

The system implements classification and ranking models to assess programming proficiency. A Decision Tree classifier achieves an F-measure of 0.912, while an SVM-Rank model attains an nDCG score of 0.962, demonstrating strong predictive performance. The proposed approach reduces dependency on conventional examinations and provides a more holistic, data-driven evaluation mechanism.

This work is based on a peer-reviewed research study published in IJIRMPS (Vol. 13, Issue 2, 2025).

---

## Problem Statement

Educational institutions and recruiters often depend on traditional examinations and subjective evaluations to assess programming skills. These methods are time-consuming, limited in scope, and overlook important psychological and behavioral factors.

This project addresses the problem of how machine learning models can be effectively employed to predict programming success, placement potential, and ranking outcomes by combining psychological assessments, programming task metrics, and questionnaire-based data into a unified predictive system.

---

## Objectives

- Identify psychological traits such as motivation, personality, and cognitive styles that influence programming success  
- Analyze programming task metrics, including source code complexity and problem-solving behavior  
- Integrate psychological and technical data into a comprehensive feature set  
- Develop and evaluate machine learning models for classification and ranking  
- Provide an automated, scalable, and objective assessment framework  

---

## Methodology

1. Data collection through assessments, programming tasks, and questionnaires  
2. Data preprocessing including normalization, missing value handling, and outlier detection  
3. Feature engineering with emphasis on code complexity metrics  
4. Model training using Decision Tree and SVM-Rank algorithms  
5. Performance evaluation using F-measure and nDCG metrics  
6. Deployment of models within a Django-based web application  

---

## System Architecture

User Inputs
├── User Resume
├── Self introduction
├── Programming task
└── Questionnaires
↓
Data Preprocessing & Feature Engineering
↓
Machine Learning Models
(Decision Tree | SVM-Rank)
↓
Prediction & Ranking Engine
↓
Django Web Application
↓
Result Visualization Dashboard


---

## Experimental Results

- Decision Tree Classifier: F-measure = 0.912  
- SVM-Rank Model: nDCG = 0.962  

Programming task-related features, particularly source code complexity metrics, were found to be the most influential predictors of programming success.

---

## Technology Stack

**Backend & Framework**
- Python
- Django

**Machine Learning & Data Processing**
- Scikit-learn
- NumPy
- Pandas
- Joblib

**Visualization**
- Matplotlib
- Seaborn

**Frontend**
- HTML
- CSS
- Bootstrap

**Database**
- SQLite (development)

---

## Project Structure

Path2job/
├── app/ # Core Django application
├── training/ # ML model training and evaluation
├── Models/ # Saved machine learning models
├── templates/ # HTML templates
├── static/ # Static files
├── media/ # User uploads (excluded from version control)
├── manage.py
├── requirements.txt
└── README.md

---

## Installation and Setup
  
```bash
1. Clone the repository
git clone https://github.com/your-username/Predicting-Programming-Success.git
cd Predicting-Programming-Success

2.Create and activate a virtual environment
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate

3.Install required dependencies
pip install -r requirements.txt

4.Run database migrations and start the server
python manage.py migrate
python manage.py runserver

5.Access the application at:
http://127.0.0.1:8000/

```
## Security and Best Practices

- Virtual environments and sensitive files are excluded from version control
- Modular architecture supports scalability and maintainability
- Dataset privacy is preserved by excluding raw sensitive data

## Applications

- Programming skill assessment
- Placement readiness prediction
- Programming contest ranking
- Educational analytics and decision support

## Future Enhancements

- Integration of deep learning models
- Cloud deployment (AWS / Azure)
- Advanced analytics dashboards
- Support for larger and more diverse datasets

## Research Publication

Predict Programming Success, IJIRMPS, Volume 13, Issue 2, March–April 2025

## Author

Mrunmai Rahatekar
AI / ML Developer | Django | Machine Learning Research

# If you find this project useful, consider starring the repository.